"""Transcript cleanup and EU PII redaction for EU speech-to-text pipelines."""
import re

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
IBAN_RE = re.compile(r"\b[A-Z]{2}\d{2}(?:[ ]?[A-Z0-9]{4}){2,7}(?:[ ]?[A-Z0-9]{1,3})?\b")
PHONE_RE = re.compile(r"(?<!\w)\+\d[\d ]{7,}\d")
FILLERS_RE = re.compile(r"\b(?:uh|um|erm)\b[,]?\s*", re.IGNORECASE)


def redact_pii(text):
    text = EMAIL_RE.sub("[EMAIL]", text)
    text = IBAN_RE.sub("[IBAN]", text)
    text = PHONE_RE.sub("[PHONE]", text)
    return text


def clean_segment(text, strip_fillers=True):
    if strip_fillers:
        text = FILLERS_RE.sub("", text)
    return re.sub(r"\s+", " ", text).strip()


def merge_segments(segments, strip_fillers=True):
    parts = [clean_segment(s, strip_fillers) for s in segments]
    return " ".join(p for p in parts if p)
