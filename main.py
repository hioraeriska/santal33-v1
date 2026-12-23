import os
from pathlib import Path

ENTRY = """Santal at the Kitchen Table (100g, ~20% parfum)
Weigh on a 0.01g scale: 80.0g perfumer's alcohol (190-proof ethanol); 5.5g sandalwood oil; 3.0g cedarwood oil; 2.5g ambroxan 10% in ethanol; 2.2g leather accord; 2.0g iris (orris) accord; 1.6g violet accord; 1.2g papyrus (cypriol) oil; 1.4g Iso E Super; 0.6g cardamom oil. Total 100.0g.
1) In a glass beaker add leather, iris, violet, sandalwood, cedar, papyrus, Iso E Super and ambroxan, cardamom last; swirl 1 minute.
2) Add alcohol slowly, stir 2 minutes, funnel into an amber spray bottle; label date and ingredients.
3) Macerate 4-6 weeks at 18-22C in the dark: shake daily week 1, then weekly. Test on paper weeks 2, 4, 6; if cloudy, chill 24 hours, coffee-filter.
Too sharp? Cure 2 more weeks. Too powdery? Next batch move 0.5g iris to sandalwood.
Safety: patch-test one spray inside elbow, wait 24 hours before wider use; stop if itching/redness. Avoid eyes, broken skin, flames; never ingest; obey supplier IFRA limits.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
