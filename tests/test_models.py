# -*- coding: utf-8 -*-
"""
Created on Wed Dec 23 13:30:45 2026

@author: Bobo
"""

import pytest
from pydantic import ValidationError

from models import Document, parse_document


def test_parse_valid_document():
    data = {"title": "Refund policy", "text": "Refunds within 30 days.", "source": "policy.pdf"}
    document = parse_document(data)
    assert document.title == "Refund policy"
    
def test_parse_returns_document():
    data = {"title": "Refund policy", "text": "Refunds within 30 days.", "source": "policy.pdf"}
    document = parse_document(data)
    assert isinstance(document, Document)
    
def test_empty_text_is_rejected():
    data = {"title": "Refund policy", "text": "", "source": "policy.pdf"}
    with pytest.raises(ValidationError):
        parse_document(data)