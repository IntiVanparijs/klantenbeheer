# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 15:04:37 2026

@author: Gebruiker
"""

from dataclasses import dataclass


@dataclass
class Klant:
    id: int
    naam: str
    email: str