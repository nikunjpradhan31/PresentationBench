"""Tests for paper/deck parsing (spec 6.2, 14.1)."""

import pymupdf
import pytest

from presentationbench.parsing.deck import parse_deck_pdf
from presentationbench.parsing.paper import parse_paper
from presentationbench.parsing.render import render_pdf_to_images
from presentationbench.schemas import RenderStatus


def _make_pdf(path, n_pages: int, text: str = "Hello") -> None:
    doc = pymupdf.open()
    for _ in range(n_pages):
        page = doc.new_page(width=400, height=300)
        page.insert_text((40, 80), text)
    doc.save(str(path))
    doc.close()


def test_parse_paper_counts(tmp_path):
    pdf = tmp_path / "paper.pdf"
    _make_pdf(pdf, 3)
    parsed = parse_paper("P1", pdf)
    assert parsed.page_count == 3
    assert len(parsed.text_blocks) == 3
    assert "Hello" in parsed.pages[0]


def test_parse_deck_page_order_and_status(tmp_path):
    pdf = tmp_path / "deck.pdf"
    _make_pdf(pdf, 2)
    slides = parse_deck_pdf("D1", pdf, image_dir=tmp_path / "img")
    assert [s.page_number for s in slides] == [1, 2]
    assert all(s.render_status == RenderStatus.ok for s in slides)
    assert slides[0].image_path is not None
    assert "Hello" in slides[0].visible_text


def test_render_page_count(tmp_path):
    pdf = tmp_path / "deck.pdf"
    _make_pdf(pdf, 4)
    imgs = render_pdf_to_images(pdf, tmp_path / "img", dpi=72)
    assert len(imgs) == 4
    assert imgs[0].name == "page_0001.png"
    assert imgs[0].exists()
