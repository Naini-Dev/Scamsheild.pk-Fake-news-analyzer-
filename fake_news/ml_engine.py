import math
import random
from collections import Counter

import numpy as np


class TfidfVectorizer:
    """
    Converts text documents into numeric TF-IDF feature vectors.

    - TF (Term Frequency): how often a word or 2-word phrase appears in one article.
    - IDF (Inverse Document Frequency): gives rarer words higher importance than
      words that appear in almost every article.
    """

    def __init__(self, ngram_range=(1, 2), min_df=1, max_features=5000):
        self.ngram_range = ngram_range
        self.min_df = min_df
        self.max_features = max_features
        self.vocabulary_ = {}
        self.feature_names_ = []
        self.idf_ = np.array([])

    def _split_into_tokens(self, document):
        """Extract single words (unigrams) and 2-word phrases (bigrams)."""
        words = document.split()
        tokens = []

        if self.ngram_range[0] <= 1 <= self.ngram_range[1]:
            tokens.extend(words)

        if self.ngram_range[1] >= 2:
            for i in range(len(words) - 1):
                tokens.append(words[i] + " " + words[i + 1])

        return tokens

    def fit(self, documents):
        """Learn the vocabulary and IDF weights from training documents only."""
        total_docs = len(documents)
        if total_docs == 0:
            raise ValueError("Cannot fit TfidfVectorizer on an empty list.")

        doc_frequency = Counter()
        total_frequency = Counter()

        for doc in documents:
            tokens = self._split_into_tokens(doc)
            total_frequency.update(tokens)
            # Count each unique token once per document for document frequency (DF)
            doc_frequency.update(set(tokens))

        # Keep tokens that appear in at least min_df documents
        kept_terms = [term for term, df in doc_frequency.items() if df >= self.min_df]

        # If vocabulary is large, keep the most frequent terms up to max_features
        kept_terms.sort(key=lambda t: (-total_frequency[t], t))
        if self.max_features:
            kept_terms = kept_terms[: self.max_features]

        kept_terms.sort()
        self.feature_names_ = kept_terms
        self.vocabulary_ = {term: idx for idx, term in enumerate(kept_terms)}

        # Smooth IDF formula: log((1 + N) / (1 + df)) + 1
        idf_values = []
        for term in kept_terms:
            df = doc_frequency[term]
            idf_values.append(math.log((1.0 + total_docs) / (1.0 + df)) + 1.0)

        self.idf_ = np.array(idf_values, dtype=float)
        return self

    def transform(self, documents):
        """Convert each document into a normalized TF-IDF number row."""
        if not self.vocabulary_:
            raise RuntimeError("Vectorizer must be fitted before transform().")

        rows = len(documents)
        cols = len(self.vocabulary_)
        matrix = np.zeros((rows, cols), dtype=float)

        for row_idx, doc in enumerate(documents):
            counts = Counter(self._split_into_tokens(doc))
            for term, count in counts.items():
                if term in self.vocabulary_:
                    col_idx = self.vocabulary_[term]
                    # Sublinear TF: 1 + log(count) reduces dominance of repeated words
                    tf = 1.0 + math.log(count)
                    matrix[row_idx, col_idx] = tf * self.idf_[col_idx]

            # L2-normalize the row so short headlines and long articles are comparable
            row_length = np.linalg.norm(matrix[row_idx])
            if row_length > 0:
                matrix[row_idx] = matrix[row_idx] / row_length

        return matrix

    def fit_transform(self, documents):
        """Fit on training text and immediately return its TF-IDF matrix."""
        return self.fit(documents).transform(documents)

    def get_feature_names_out(self):
        return list(self.feature_names_)


class LogisticRegressionClassifier:
    """
    Binary Logistic Regression model to classify news as FAKE (0) or REAL (1).

    It learns a weight for every TF-IDF word/phrase and uses the sigmoid function
    to output an estimated probability between 0 and 1.
    """

    def __init__(self, learning_rate=2.0, max_iter=1500, regularization=0.004):
        self.learning_rate = learning_rate
        self.max_iter = max_iter
        self.regularization = regularization
        self.classes_ = np.array(["FAKE", "REAL"])
        self.coef_ = np.array([])
        self.intercept_ = 0.0

    def _sigmoid(self, z):
        """Convert any raw score into a probability between 0 and 1."""
        z = np.clip(z, -30.0, 30.0)
        return 1.0 / (1.0 + np.exp(-z))

    def fit(self, x_train, y_train):
        """Train weights using gradient descent on labeled training examples."""
        n_samples, n_features = x_train.shape
        if n_samples == 0:
            raise ValueError("Cannot train on empty data.")

        # Convert text labels into numbers: REAL -> 1, FAKE -> 0
        y_numeric = np.array([1.0 if label == "REAL" else 0.0 for label in y_train])

        weights = np.zeros(n_features, dtype=float)
        bias = 0.0

        for _ in range(self.max_iter):
            # Step 1: Compute linear score and convert to probability
            linear_score = np.dot(x_train, weights) + bias
            predicted_prob = self._sigmoid(linear_score)

            # Step 2: Measure error and compute how much to adjust weights & bias
            error = predicted_prob - y_numeric
            grad_weights = (np.dot(x_train.T, error) / n_samples) + (self.regularization * weights)
            grad_bias = float(np.mean(error))

            # Step 3: Update weights in the direction that lowers error
            weights = weights - self.learning_rate * grad_weights
            bias = bias - self.learning_rate * grad_bias

        self.coef_ = weights.reshape(1, -1)
        self.intercept_ = bias
        return self

    def predict_proba(self, x_data):
        """Return [P(FAKE), P(REAL)] for each input row."""
        if self.coef_.size == 0:
            raise RuntimeError("Model must be trained before predict_proba().")

        linear_score = np.dot(x_data, self.coef_[0]) + self.intercept_
        prob_real = self._sigmoid(linear_score)
        prob_fake = 1.0 - prob_real
        return np.column_stack([prob_fake, prob_real])

    def predict(self, x_data):
        """Return 'REAL' if P(REAL) >= 0.5, otherwise 'FAKE'."""
        probs = self.predict_proba(x_data)
        labels = []
        for prob_fake, prob_real in probs:
            labels.append("REAL" if prob_real >= 0.5 else "FAKE")
        return np.array(labels)


def stratified_train_test_split(texts, labels, test_size=0.2, random_state=42):
    """
    Split dataset into 80% train and 20% test while keeping the same ratio
    of REAL and FAKE articles in both sets.
    """
    rng = random.Random(random_state)
    real_indices = [i for i, lbl in enumerate(labels) if lbl == "REAL"]
    fake_indices = [i for i, lbl in enumerate(labels) if lbl == "FAKE"]

    rng.shuffle(real_indices)
    rng.shuffle(fake_indices)

    n_real_test = max(1, round(len(real_indices) * test_size))
    n_fake_test = max(1, round(len(fake_indices) * test_size))

    test_indices = real_indices[:n_real_test] + fake_indices[:n_fake_test]
    train_indices = real_indices[n_real_test:] + fake_indices[n_fake_test:]

    rng.shuffle(train_indices)
    rng.shuffle(test_indices)

    x_train = [texts[i] for i in train_indices]
    x_test = [texts[i] for i in test_indices]
    y_train = [labels[i] for i in train_indices]
    y_test = [labels[i] for i in test_indices]
    return x_train, x_test, y_train, y_test


def compute_classification_metrics(y_true, y_pred, positive_label="FAKE"):
    """
    Calculate Accuracy, Precision, Recall, F1 Score, and Confusion Matrix
    from true labels and model predictions.
    """
    negative_label = "REAL" if positive_label == "FAKE" else "FAKE"
    tp = tn = fp = fn = 0

    for actual, predicted in zip(y_true, y_pred):
        if actual == positive_label and predicted == positive_label:
            tp += 1
        elif actual == negative_label and predicted == negative_label:
            tn += 1
        elif actual == negative_label and predicted == positive_label:
            fp += 1
        elif actual == positive_label and predicted == negative_label:
            fn += 1

    total = len(y_true)
    accuracy = (tp + tn) / total if total else 0.0
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1_score = (2 * precision * recall) / (precision + recall) if (precision + recall) else 0.0

    return {
        "accuracy": round(accuracy, 4),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1_score, 4),
        "positive_label": positive_label,
        "labels": [negative_label, positive_label],
        # Row 0 = actual REAL [TN, FP], Row 1 = actual FAKE [FN, TP]
        "confusion_matrix": [[tn, fp], [fn, tp]],
        "counts": {"tp": tp, "tn": tn, "fp": fp, "fn": fn},
        "test_samples": total,
    }
