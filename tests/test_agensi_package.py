from pathlib import Path


def test_agensi_skill_exists_and_is_self_contained():
    text = (Path(__file__).resolve().parents[1] / "agensi" / "SKILL.md").read_text(encoding="utf-8")
    assert text.startswith("---\n")
    assert "name: medical-document-pubmed-research-assistant" in text
    assert "Use only currently available" in text
    assert "Do not send full medical documents" in text
    assert "never install" in text.lower() or "Never" in text


def test_skill_has_no_executable_bootstrap_code_blocks():
    text = (Path(__file__).resolve().parents[1] / "agensi" / "SKILL.md").read_text(encoding="utf-8")
    assert "```bash" not in text and "```sh" not in text
    assert "```powershell" not in text and "```python" not in text
    assert "git clone https://" not in text
