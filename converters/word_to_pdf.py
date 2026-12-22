"""Convert a Word document in a working directory unique to the request."""

import platform
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import streamlit as st


def convert_word_to_pdf(docx_file):
    try:
        with TemporaryDirectory() as work_dir:
            work_path = Path(work_dir)
            source = work_path / "input.docx"
            output = work_path / "input.pdf"
            source.write_bytes(docx_file.getbuffer())

            if platform.system() == "Windows":
                from docx2pdf import convert

                convert(str(source), str(output))
            else:
                profile = (work_path / "libreoffice").as_uri()
                subprocess.run(
                    [
                        "lowriter", f"-env:UserInstallation={profile}", "--headless",
                        "--convert-to", "pdf", "--outdir", work_dir, str(source),
                    ],
                    check=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    timeout=120,
                )

            return output.read_bytes()
    except Exception as exc:
        st.error(f"Conversion failed: {exc}")
        return None
