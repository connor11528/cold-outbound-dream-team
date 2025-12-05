"""
CSV handling utilities for lead data import/export.
"""

from pathlib import Path
from typing import Any

import pandas as pd
from pydantic import BaseModel


class ColumnAnalysis(BaseModel):
    """Analysis of a CSV column."""
    
    name: str
    dtype: str
    non_null_count: int
    null_count: int
    sample_values: list[str]
    is_email_column: bool = False
    is_name_column: bool = False
    is_company_column: bool = False
    is_linkedin_column: bool = False
    is_website_column: bool = False
    is_phone_column: bool = False


class CSVAnalysisResult(BaseModel):
    """Result of CSV analysis."""
    
    total_rows: int
    total_columns: int
    columns: list[ColumnAnalysis]
    has_email: bool = False
    has_name: bool = False
    has_company: bool = False
    has_linkedin: bool = False
    has_website: bool = False
    has_phone: bool = False
    missing_emails_count: int = 0
    enrichment_recommendations: list[str] = []


def analyze_csv_columns(file_path: str | Path) -> CSVAnalysisResult:
    """
    Analyze a CSV file to understand its structure and identify enrichment needs.
    
    Args:
        file_path: Path to the CSV file
        
    Returns:
        CSVAnalysisResult with column analysis and recommendations
    """
    df = pd.read_csv(file_path)
    
    columns_analysis = []
    has_email = False
    has_name = False
    has_company = False
    has_linkedin = False
    has_website = False
    has_phone = False
    
    email_keywords = ["email", "e-mail", "mail", "correo"]
    name_keywords = ["name", "first", "last", "full", "nombre", "contact"]
    company_keywords = ["company", "organization", "org", "business", "empresa", "employer"]
    linkedin_keywords = ["linkedin", "li_url", "profile_url", "social"]
    website_keywords = ["website", "url", "domain", "web", "site", "homepage"]
    phone_keywords = ["phone", "mobile", "cell", "tel", "telefono", "number"]
    
    for col in df.columns:
        col_lower = col.lower()
        non_null = df[col].notna().sum()
        null_count = df[col].isna().sum()
        
        # Get sample values (non-null)
        sample_values = df[col].dropna().head(3).astype(str).tolist()
        
        # Detect column type
        is_email = any(kw in col_lower for kw in email_keywords)
        is_name = any(kw in col_lower for kw in name_keywords)
        is_company = any(kw in col_lower for kw in company_keywords)
        is_linkedin = any(kw in col_lower for kw in linkedin_keywords)
        is_website = any(kw in col_lower for kw in website_keywords)
        is_phone = any(kw in col_lower for kw in phone_keywords)
        
        if is_email:
            has_email = True
        if is_name:
            has_name = True
        if is_company:
            has_company = True
        if is_linkedin:
            has_linkedin = True
        if is_website:
            has_website = True
        if is_phone:
            has_phone = True
        
        columns_analysis.append(ColumnAnalysis(
            name=col,
            dtype=str(df[col].dtype),
            non_null_count=int(non_null),
            null_count=int(null_count),
            sample_values=sample_values,
            is_email_column=is_email,
            is_name_column=is_name,
            is_company_column=is_company,
            is_linkedin_column=is_linkedin,
            is_website_column=is_website,
            is_phone_column=is_phone,
        ))
    
    # Calculate missing emails
    missing_emails_count = 0
    if has_email:
        email_cols = [c for c in columns_analysis if c.is_email_column]
        if email_cols:
            missing_emails_count = email_cols[0].null_count
    else:
        missing_emails_count = len(df)
    
    # Generate recommendations
    recommendations = []
    if not has_email:
        recommendations.append("Use LeadMagic Email Finder to discover email addresses")
    elif missing_emails_count > 0:
        recommendations.append(f"Use LeadMagic Email Finder for {missing_emails_count} missing emails")
    
    if has_email:
        recommendations.append("Use LeadMagic Email Validation to verify existing emails")
    
    if has_linkedin:
        recommendations.append("Use LeadMagic Profile Search to enrich LinkedIn data")
    
    if not has_company and has_name:
        recommendations.append("Use LeadMagic to find company information")
    
    if has_website:
        recommendations.append("Use Firecrawl to scrape company websites for context")
    
    if not has_phone:
        recommendations.append("Use LeadMagic Mobile Finder to discover phone numbers")
    
    return CSVAnalysisResult(
        total_rows=len(df),
        total_columns=len(df.columns),
        columns=columns_analysis,
        has_email=has_email,
        has_name=has_name,
        has_company=has_company,
        has_linkedin=has_linkedin,
        has_website=has_website,
        has_phone=has_phone,
        missing_emails_count=missing_emails_count,
        enrichment_recommendations=recommendations,
    )


class CSVHandler:
    """Handler for CSV file operations."""
    
    def __init__(self, file_path: str | Path):
        """
        Initialize CSV handler.
        
        Args:
            file_path: Path to the CSV file
        """
        self.file_path = Path(file_path)
        self.df = pd.read_csv(file_path)
        self.analysis = analyze_csv_columns(file_path)
    
    def get_rows_needing_email(self) -> pd.DataFrame:
        """Get rows that need email enrichment."""
        if not self.analysis.has_email:
            return self.df
        
        email_col = next(
            (c.name for c in self.analysis.columns if c.is_email_column),
            None
        )
        if email_col:
            return self.df[self.df[email_col].isna()]
        return pd.DataFrame()
    
    def get_rows_with_email(self) -> pd.DataFrame:
        """Get rows that have emails (for validation)."""
        if not self.analysis.has_email:
            return pd.DataFrame()
        
        email_col = next(
            (c.name for c in self.analysis.columns if c.is_email_column),
            None
        )
        if email_col:
            return self.df[self.df[email_col].notna()]
        return pd.DataFrame()
    
    def update_row(self, index: int, updates: dict[str, Any]) -> None:
        """Update a row with new data."""
        for col, value in updates.items():
            if col not in self.df.columns:
                self.df[col] = None
            self.df.at[index, col] = value
    
    def save(self, output_path: str | Path | None = None) -> Path:
        """
        Save the DataFrame to CSV.
        
        Args:
            output_path: Optional output path. Defaults to adding '_enriched' suffix.
            
        Returns:
            Path to the saved file
        """
        if output_path is None:
            output_path = self.file_path.parent / f"{self.file_path.stem}_enriched.csv"
        
        output_path = Path(output_path)
        self.df.to_csv(output_path, index=False)
        return output_path
    
    def to_lead_list(self) -> list[dict[str, Any]]:
        """Convert DataFrame to list of lead dictionaries."""
        return self.df.to_dict(orient="records")

