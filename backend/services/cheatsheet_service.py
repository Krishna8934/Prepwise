"""
Cheatsheet service for Prepwise.
Serves curated cheatsheets and generates real-time custom company cheatsheets
using Groq LLM (llama-3.3-70b-versatile).
"""

import logging
from typing import Dict, Any, List, Optional
try:
    from backend.data.company_cheatsheets import COMPANY_CHEATSHEETS, get_cheatsheet_list, get_company_cheatsheet
    from backend.services.groq_service import groq_service
except ImportError:
    from data.company_cheatsheets import COMPANY_CHEATSHEETS, get_cheatsheet_list, get_company_cheatsheet
    from services.groq_service import groq_service

logger = logging.getLogger(__name__)

class CheatsheetService:
    def get_all_summaries(self) -> List[Dict[str, Any]]:
        return get_cheatsheet_list()

    def get_cheatsheet(self, company_name: str) -> Dict[str, Any]:
        return get_company_cheatsheet(company_name)

    def generate_custom_cheatsheet(
        self,
        company_name: str,
        role: str = "Software Engineer",
        candidate_skills: Optional[List[str]] = None,
        resume_summary: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Dynamically synthesize a comprehensive, production-grade company cheatsheet
        using Groq LLM for any requested company or niche tech track.
        """
        # If the requested company already exists in curated data and no custom role or resume is requested, return curated
        clean_name = company_name.strip()
        matched = None
        for key, val in COMPANY_CHEATSHEETS.items():
            if key.lower() == clean_name.lower():
                matched = val
                break

        if matched and role in ["Software Engineer", "General", ""] and not resume_summary:
            return matched

        if not groq_service.is_configured():
            logger.warning("Groq not configured; returning fallback company cheatsheet.")
            if matched:
                return matched
            return get_company_cheatsheet("TCS")

        system_prompt = (
            "You are an elite Placement Director, FAANG Principal Engineer, and Senior Corporate Recruiter. "
            "You create comprehensive, hyper-accurate, insider company interview cheatsheets for candidates. "
            "Your response must be a single valid JSON object following the exact schema provided."
        )

        skills_str = ", ".join(candidate_skills) if candidate_skills else "General CS, Python, Java, SQL, Web Dev"
        resume_context = f"\nCandidate Background Context: {resume_summary}" if resume_summary else ""

        user_prompt = f"""
Generate an exhaustive, insider company placement cheatsheet for:
Company: {clean_name}
Target Role: {role}
Key Skills Context: {skills_str}
{resume_context}

Return a JSON object with this exact structure:
{{
  "company": "{clean_name}",
  "fullName": "Full legal or well-known name of {clean_name}",
  "tagline": "A punchy 1-line recruitment tagline explaining their hiring standard",
  "badge": "{clean_name} {role} Placement Track",
  "brandColor": "#0284c7",
  "accentGradient": "from-blue-600 via-indigo-600 to-slate-900",
  "hiringTracks": [
    {{"name": "Standard Track", "package": "Salary range or stipend", "focus": "Primary hiring focus"}}
  ],
  "overview": "3-4 sentences explaining this company's hiring mindset, technical bar, culture, and interview expectations.",
  "selectionRounds": [
    {{
      "round": "Round 1",
      "title": "Online Assessment / Technical Screen",
      "duration": "60-90 mins",
      "format": "Online / Video",
      "topics": ["topic 1", "topic 2"],
      "cutoffTip": "Concrete actionable tip on clearing this round"
    }},
    {{
      "round": "Round 2",
      "title": "Technical Deep Dive",
      "duration": "45-60 mins",
      "format": "1-on-1 Coding & Architecture",
      "topics": ["topic 1", "topic 2"],
      "cutoffTip": "Insider advice on what interviewers look for"
    }},
    {{
      "round": "Round 3",
      "title": "Managerial & Culture Fit",
      "duration": "30-45 mins",
      "format": "Behavioral / Values",
      "topics": ["Leadership", "Teamwork", "Relocation/Work ethic"],
      "cutoffTip": "How to answer without triggering red flags"
    }}
  ],
  "coreTopicsChecklist": [
    {{
      "category": "Core Technical Areas",
      "items": ["Item 1", "Item 2", "Item 3", "Item 4"]
    }}
  ],
  "frequentQuestions": [
    {{
      "id": "q1",
      "question": "Realistic high-yield technical question asked by {clean_name}",
      "category": "Core CS / Architecture / DSA",
      "frequency": "Asked in 80%+ interviews",
      "difficulty": "Medium",
      "interviewerExpectation": "What the interviewer secretly looks for in the answer",
      "modelAnswer": "Thorough, authoritative textbook-quality answer explaining the concept with nuance.",
      "keyBulletPoints": ["Point 1", "Point 2", "Point 3"],
      "commonPitfalls": ["Common mistake that causes rejection"],
      "followUpQuestions": ["Likely follow-up 1", "Likely follow-up 2"]
    }},
    {{
      "id": "q2",
      "question": "Second realistic technical or algorithmic question",
      "category": "Database / Systems / Coding",
      "frequency": "Asked in 75%+ interviews",
      "difficulty": "Hard",
      "interviewerExpectation": "Expected candidate thought process",
      "modelAnswer": "Authoritative explanation with concrete details.",
      "keyBulletPoints": ["Point 1", "Point 2"],
      "commonPitfalls": ["Pitfall to avoid"],
      "followUpQuestions": ["Follow-up question"]
    }},
    {{
      "id": "q3",
      "question": "Third realistic question specific to {clean_name}",
      "category": "Problem Solving / Practical",
      "frequency": "High yield",
      "difficulty": "Medium",
      "interviewerExpectation": "Key evaluation criteria",
      "modelAnswer": "Detailed answer.",
      "keyBulletPoints": ["Point 1", "Point 2"],
      "commonPitfalls": ["Pitfall to avoid"],
      "followUpQuestions": ["Follow-up question"]
    }}
  ],
  "behavioralAndHR": [
    {{
      "question": "Company-specific behavioral question for {clean_name}",
      "strategy": "Recruiter strategy on how to frame the story",
      "modelAnswer": "Exemplary answer demonstrating company values",
      "starFormat": {{
        "situation": "Context",
        "task": "Objective",
        "action": "Specific personal action taken",
        "result": "Quantifiable positive impact"
      }}
    }}
  ],
  "cheatCodesAndLastMinute": [
    "⚡ 60-minute quick revision tip 1",
    "⚡ 60-minute quick revision tip 2",
    "⚡ Red flag to strictly avoid in {clean_name} interviews",
    "⚡ Recruiter insider secret"
  ],
  "codingSnippets": [
    {{
      "title": "High-Frequency Code Pattern for {clean_name}",
      "language": "python",
      "explanation": "Why this snippet is frequently tested",
      "code": "# Clean commented code\\n"
    }}
  ]
}}
"""

        try:
            logger.info(f"Generating dynamic cheatsheet for {clean_name} ({role}) using Groq LLM...")
            result = groq_service.call_json_llm(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                temperature=0.35,
                max_tokens=3200
            )
            # Ensure required keys exist
            if "company" not in result:
                result["company"] = clean_name
            if "fullName" not in result:
                result["fullName"] = clean_name
            if "frequentQuestions" not in result or not result["frequentQuestions"]:
                result["frequentQuestions"] = get_company_cheatsheet("TCS").get("frequentQuestions", [])
            return result
        except Exception as e:
            logger.error(f"Failed to generate dynamic cheatsheet for {clean_name}: {e}")
            fallback = dict(get_company_cheatsheet(clean_name))
            fallback["company"] = clean_name
            fallback["fullName"] = clean_name
            return fallback

cheatsheet_service = CheatsheetService()
