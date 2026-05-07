"""
waste_management - A comprehensive Waste Management System Package.

This package provides tools for managing waste collection, processing,
recycling analysis, and reporting for a municipal waste management system.

Modules:
    waste_collection : Handles waste registration, fee calculation,
                       pickup scheduling, and daily summaries.
    waste_processing : Handles waste classification, recycling rate
                       calculation, capacity checks, and report generation.
"""

from . import waste_collection
from . import waste_processing
__all__ = ["waste_collection", "waste_processing"]

__author__ = "Harshit"
