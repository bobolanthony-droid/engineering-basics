# -*- coding: utf-8 -*-
"""
Created on Wed Dec 23 12:57:35 2026

@author: Bobo
"""

from pydantic import BaseModel, Field


class Document(BaseModel):
    title: str = Field(min_length=1)
    text: str = Field(min_length=1)
    source: str = Field(min_length=1)
    
def parse_document(data: dict) -> Document:
    document=Document.model_validate(data)
    return document