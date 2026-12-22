"""Convert a PDF in a working directory unique to the request."""

from pathlib import Path
from tempfile import TemporaryDirectory

import streamlit as st
from pdf2docx import Converter


def convert_pdf_to_word(pdf_file):
    try:
        with TemporaryDirectory() as work_dir:
            source = Path(work_dir) / "input.pdf"
            output = Path(work_dir) / "output.docx"
            source.write_bytes(pdf_file.read())

            converter = Converter(str(source))
            try:
                converter.convert(str(output), start=0, end=None)
            finally:
                converter.close()

            return output.read_bytes()
    except Exception as exc:
        st.error(f"Conversion failed: {exc}")
        return None
