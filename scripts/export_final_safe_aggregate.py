"""Export strictly aggregate-only final results from the private Kaggle run.

Tweet text, source IDs, hashed keys, per-record predictions, and credentials
are never downloaded or logged. Only the approved final grouped research
report is accessed. Output remains a model-predicted descriptive result.
"""
import base64
import gzip
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import time

FINAL_REF = "keplaxo/vax-full-corpus-research-report-20261019"
FILE = "full_corpus_research_report.json"
RETRIES = (10, 20, 40)
SAFE_KEYS = (
    "created_utc", "title", "study_scope", "n_original_source_rows",
    "n_blank_text_rows", "n_nonblank_tweet_events",
    "n_sha256_unique_texts", "duplicate_event_rows", "shards_covered",
    "sentiment_kernels_complete", "stance_kernels_complete",
    "english_screened_unique", "english_screened_raw_events",
    "predicted_sentiment_unique", "predicted_sentiment_original_events",
    "predicted_english_sentiment_unique",
    "predicted_english_sentiment_original_events",
    "predicted_exploratory_stance_unique_english",
    "predicted_exploratory_stance_original_events_english",
    "predicted_stance_abstained_unique",
    "predicted_stance_abstained_raw_events",
    "yearly_unique_text_statistics", "yearly_original_event_statistics",
    "source_original_event_statistics", "model_revisions",
    "interpretation", "accuracy_measured",
    "stance_prevalence_validated",
    "language_screen_independently_validated",
    "medical_causality_evaluated", "all_source_text_kept_private",
    "record_level_prediction_data_exported",
)

def kaggle(*args, timeout=200):
    return subprocess.run(["kaggle", *args], capture_output=True,
                          text=True, timeout=timeout)

def get_aggregate():
    status = kaggle("kernels", "status", FINAL_REF)
    if status.returncode != 0 or not re.search(
        r"KernelWorkerStatus\.COMPLETE\b", status.stdout
    ):
        raise RuntimeError("Private final Kaggle kernel not COMPLETE")
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        for attempt, delay in enumerate((*RETRIES, 0)):
            p = kaggle(
                "kernels", "output", FINAL_REF, "-p", tmp,
                "--file-pattern", r".*full_corpus_research_report\.json$",
            )
            found = list(root.rglob(FILE))
            if p.returncode == 0 and len(found) == 1:
                return json.loads(found[0].read_text(encoding="utf-8"))
            if attempt < len(RETRIES):
                time.sleep(delay)
    raise RuntimeError("Approved aggregate report unavailable from Kaggle")

def count_labels(mapping):
    return sum(int(n) for n in mapping.values())

def validate(data):
    if any(k not in data for k in SAFE_KEYS):
        raise RuntimeError("Incomplete aggregate report")
    if (data["n_original_source_rows"] != 2285081 or
        data["n_sha256_unique_texts"] != 1944361 or
        data["shards_covered"] != 64 or
        data["sentiment_kernels_complete"] != 64 or
        data["stance_kernels_complete"] != 64 or
        data["accuracy_measured"] is not False or
        data["stance_prevalence_validated"] is not False or
        data["all_source_text_kept_private"] is not True or
        data["record_level_prediction_data_exported"] is not False):
        raise RuntimeError("Final approved source/validity gate failed")
    if data["n_nonblank_tweet_events"] + data["n_blank_text_rows"] != 2285081:
        raise RuntimeError("Source-event denominator mismatch")
    if count_labels(data["predicted_sentiment_unique"]) != 1944361:
        raise RuntimeError("Unique multilingual sentiment coverage mismatch")
    if (count_labels(data["predicted_sentiment_original_events"]) !=
            data["n_nonblank_tweet_events"]):
        raise RuntimeError("Original-event sentiment coverage mismatch")
    for field, denominator in (
        ("predicted_english_sentiment_unique", "english_screened_unique"),
        ("predicted_exploratory_stance_unique_english", "english_screened_unique"),
        ("predicted_english_sentiment_original_events",
         "english_screened_raw_events"),
        ("predicted_exploratory_stance_original_events_english",
         "english_screened_raw_events"),
    ):
        if count_labels(data[field]) != data[denominator]:
            raise RuntimeError("English model coverage mismatch: " + field)
    for field, denominator in (
        ("yearly_unique_text_statistics", "n_sha256_unique_texts"),
        ("yearly_original_event_statistics", "n_nonblank_tweet_events"),
        ("source_original_event_statistics", "n_nonblank_tweet_events"),
    ):
        groups = data[field]
        if not isinstance(groups, dict) or sum(
                int(v["rows"]) for v in groups.values()) != data[denominator]:
            raise RuntimeError("Aggregate dimension inconsistent: " + field)
        for key, group in groups.items():
            if not re.fullmatch(r"[a-zA-Z0-9._ -]{1,70}", str(key)):
                raise RuntimeError("Unexpected dimension key")
            if (count_labels(group["multilingual_sentiment"]) != group["rows"] or
                count_labels(group["english_sentiment"]) !=
                   group["english_eligible"] or
                count_labels(group["deberta_stance"]) !=
                   group["english_eligible"]):
                raise RuntimeError("Aggregate group coverage inconsistent")
    if sum(int(v["rows"]) for v in data[
            "yearly_unique_text_statistics"].values()) != 1944361:
        raise RuntimeError("Yearly unique-text numerator mismatch")

def main():
    data = get_aggregate()
    validate(data)
    safe = {name: data[name] for name in SAFE_KEYS}
    output = pathlib.Path("vax_safe_results")
    output.mkdir(exist_ok=True)
    serialized = json.dumps(safe, sort_keys=True,
                            ensure_ascii=True, separators=(",", ":"))
    (output / FILE).write_text(serialized + "\n", encoding="utf-8")
    packed = base64.b64encode(gzip.compress(serialized.encode(
        "utf-8"), mtime=0)).decode("ascii")
    print("VAX_SAFE_RESULT_SCHEMA approved_aggregate_only")
    print("VAX_SAFE_RESULT_SHA256 " +
          hashlib.sha256(serialized.encode("utf-8")).hexdigest())
    print("VAX_SAFE_RESULT_GZIP_B64 " + packed)
    print("VAX_SAFE_RESULT_COUNTS " + json.dumps({
        "raw_rows": safe["n_original_source_rows"],
        "distinct_texts": safe["n_sha256_unique_texts"],
        "stance_shards": safe["stance_kernels_complete"],
        "year_groups": len(safe["yearly_unique_text_statistics"]),
        "source_groups": len(safe["source_original_event_statistics"]),
    }, sort_keys=True))

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        # Do not log credentials, private Kaggle stdout, or source content.
        print("VAX_SAFE_EXPORT_BLOCKED", type(exc).__name__, str(exc),
              file=sys.stderr)
        sys.exit(1)
