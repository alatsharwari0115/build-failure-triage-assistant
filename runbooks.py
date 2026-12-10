from pathlib import Path
import re

folder = Path(__file__).resolve().parent / "runbooks"


def load_runbooks():
    runbooks = {}

    for file_path in sorted(folder.glob("*.md")):
        if not file_path.is_file():
            continue

        name = file_path.stem  # File name without .md (matches expected_runbook)
        content = file_path.read_text(encoding="utf-8")

        symptoms = ""
        likely_root_cause = ""
        steps = []

        for section in re.split(r"^## ", content, flags=re.M):
            section = section.strip()
            if not section:
                continue
        
            lines = section.splitlines()
            heading = lines[0].strip().lower()
            body_lines = [line.strip() for line in lines[1:] if line.strip()]

            if "symptom" in heading:
                symptoms = "\n".join(body_lines)
            elif "root cause" in heading:
                likely_root_cause = "\n".join(body_lines)
            elif "step" in heading:
                steps = [line for line in body_lines if line[0].isdigit()]

        runbooks[name] = {
            "symptoms": symptoms,
            "likely_root_cause": likely_root_cause,
            "steps": steps,
        }

    return runbooks


STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "has", "have", "in", "is", "it", "of", "on", "or", "that", "the",
    "to", "was", "were", "will", "with",
}

def tokenize(text):
    tokens = re.findall(r"[a-z0-9_]+", text.lower())
    return {t for t in tokens if len(t) > 2 and t not in STOP_WORDS}

def best_runbook(log_text: str, runbooks: dict[str, dict[str, str | list[str]]]) -> tuple[str | None, int]:
    log_tokens = tokenize(log_text)
    if not log_tokens:
        return (None, 0)
    
    best_name: str | None = None
    best_score = 0

    for name, parts in runbooks.items():
        # Combine symptoms, root cause, and steps into one searchable string
        combined_text = parts.get("symptoms", "")

        rb_tokens = tokenize(combined_text)
        score = len(log_tokens & rb_tokens)

        if score > best_score:
            best_score = score
            best_name = name

    return (best_name, best_score)
            

if __name__ == "__main__":
    loaded = load_runbooks()
    # for rb_name, parts in loaded.items():
    #     print(f"=== {rb_name} ===")
    #     print("Symptoms:", parts["symptoms"])
    #     print("Root Cause:", parts["likely_root_cause"])
    #     print("Steps:", parts["steps"])
    #     print()
