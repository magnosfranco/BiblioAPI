"""O resumo do CI conta o JUnit sem chamar o pytest de novo."""

from pathlib import Path

from scripts.resumo_pytest_ci import resumir


def test_resumo_separa_falha_e_pulo(tmp_path: Path) -> None:
    xml = tmp_path / "pytest.xml"
    xml.write_text(
        """<?xml version="1.0" encoding="utf-8"?>
<testsuites>
  <testsuite name="pytest" tests="3">
    <testcase classname="tests.test_saude" name="test_ok" />
    <testcase classname="tests.test_saude" name="test_falha">
      <failure message="assert 0" />
    </testcase>
    <testcase classname="tests.test_saude" name="test_pula">
      <skipped message="depois" />
    </testcase>
  </testsuite>
</testsuites>
""",
        encoding="utf-8",
    )
    texto = resumir(xml)
    assert "- Total: 3" in texto
    assert "- Passou: 1" in texto
    assert "- Falhou: 1" in texto
    assert "- Pulou: 1" in texto
    assert "`tests.test_saude::test_falha`" in texto
