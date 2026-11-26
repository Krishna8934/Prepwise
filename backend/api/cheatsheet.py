"""
Cheatsheet API Router for Prepwise.
Provides endpoints for curated company cheatsheets and dynamic on-demand AI cheatsheet generation.
"""

import logging
from typing import Dict, Any, List, Optional
from fastapi import APIRouter, HTTPException, Path, Body
from pydantic import BaseModel, Field

try:
    from backend.services.cheatsheet_service import cheatsheet_service
    from backend.services.groq_service import groq_service
except ImportError:
    from services.cheatsheet_service import cheatsheet_service
    from services.groq_service import groq_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/cheatsheet", tags=["Company Cheatsheet"])

class CustomCheatsheetRequest(BaseModel):
    company_name: str = Field(..., min_length=1, description="Company name, e.g. Goldman Sachs, TCS, Netflix")
    role: Optional[str] = Field(default="Software Engineer", description="Target job title or role")
    candidate_skills: Optional[List[str]] = Field(default_factory=list, description="Optional skills list to tailor content")
    resume_summary: Optional[str] = Field(default="", description="Optional candidate background or resume summary")

@router.get("/list")
async def list_company_cheatsheets():
    """Retrieve lightweight summary list of all pre-curated company cheatsheets."""
    try:
        summaries = cheatsheet_service.get_all_summaries()
        return {
            "success": True,
            "count": len(summaries),
            "companies": summaries
        }
    except Exception as e:
        logger.error(f"Failed to list company cheatsheets: {e}")
        raise HTTPException(status_code=500, detail="Failed to retrieve company cheatsheets list.")

@router.get("/{company_name}")
async def get_single_cheatsheet(company_name: str = Path(..., description="Name of company, e.g. TCS, Infosys, Amazon")):
    """Retrieve exhaustive cheatsheet and round blueprint for a specific company."""
    data = cheatsheet_service.get_cheatsheet(company_name)
    if not data:
        raise HTTPException(status_code=404, detail=f"Cheatsheet for '{company_name}' not found.")
    return {
        "success": True,
        "cheatsheet": data
    }

@router.post("/generate")
async def generate_custom_company_cheatsheet(payload: CustomCheatsheetRequest):
    """
    Generate an exhaustive, insider company placement cheatsheet on-the-fly
    for any company or role using Groq LLM.
    """
    if not groq_service.is_configured():
        raise HTTPException(
            status_code=403,
            detail="Groq API Key Required: An active Groq API key is required to generate custom company cheatsheets using Llama-3.3-70b. Please enter your key in the top bar."
        )

    company_name = payload.company_name.strip()
    if not company_name:
        raise HTTPException(status_code=400, detail="Company name cannot be empty.")

    try:
        data = cheatsheet_service.generate_custom_cheatsheet(
            company_name=company_name,
            role=payload.role or "Software Engineer",
            candidate_skills=payload.candidate_skills,
            resume_summary=payload.resume_summary
        )
        return {
            "success": True,
            "cheatsheet": data,
            "is_ai_generated": True
        }
    except Exception as e:
        logger.error(f"Error generating cheatsheet for {company_name}: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to generate cheatsheet for {company_name}: {str(e)}")

@router.get("/quick-tips/all")
async def get_quick_tips():
    """Get fast 60-minute revision cheat codes across all major companies."""
    tips = [
        {"company": "TCS", "tip": "Revise Method Overloading vs Overriding and the SQL query for 2nd highest salary."},
        {"company": "Infosys", "tip": "Always dry-run your algorithm ALOUD step-by-step; silent coding is penalized."},
        {"company": "Amazon", "tip": "Strictly format every behavioral answer into STAR: Situation, Task, Action, and quantifiable Result."},
        {"company": "Wipro", "tip": "State pass-by-value vs reference and Stack vs Heap memory allocations clearly."},
        {"company": "Accenture", "tip": "Understand IaaS vs PaaS vs SaaS with concrete AWS/Azure examples and HTTP status codes."},
        {"company": "Google", "tip": "Verify edge cases (empty inputs, null, overflow) before writing algorithmic logic."},
        {"company": "Startup", "tip": "Show high agency; talk about real trade-offs you made when building side projects."}
    ]
    return {
        "success": True,
        "tips": tips
    }
