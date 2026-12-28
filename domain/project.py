# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 15:05:35 2026

@author: Gebruiker
"""

from dataclasses import dataclass


@dataclass
class Project:
    id: int
    klant_id: int
    titel: str
    status: str