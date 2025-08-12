import json
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, asdict
from datetime import datetime
import logging
from enum import Enum

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class IndustryType(Enum):
    TECHNOLOGY = "technology"
    FINANCE = "finance"
    HEALTHCARE = "healthcare"
    CONSULTING = "consulting"
    MARKETING = "marketing"
    EDUCATION = "education"
    MANUFACTURING = "manufacturing"
    OTHER = "other"

class ExperienceLevel(Enum):
    JUNIOR = "0-2 years"
    MID = "3-7 years" 
    SENIOR = "8-15 years"
    EXECUTIVE = "15+ years"

@dataclass
class Mentor:
    id: str
    name: str
    designation: str
    industry: IndustryType
    experience_years: int
    skills: List[str]
    availability: bool
    max_mentees: int
    current_mentees: List[str]
    preferred_mentee_level: List[str]  # beginner, intermediate, advanced
    location: str
    bio: str
    
    @property
    def experience_level(self) -> ExperienceLevel:
        if self.experience_years <= 2:
            return ExperienceLevel.JUNIOR
        elif self.experience_years <= 7:
            return ExperienceLevel.MID
        elif self.experience_years <= 15:
            return ExperienceLevel.SENIOR
        else:
            return ExperienceLevel.EXECUTIVE
    
    @property
    def available_slots(self) -> int:
        return self.max_mentees - len(self.current_mentees)

@dataclass
class Mentee:
    id: str
    name: str
    batch: str
    industry_preference: List[IndustryType]
    career_goals: List[str]
    current_level: str  # beginner, intermediate, advanced
    skills_to_develop: List[str]
    location: str
    background: str
    specific_requirements: str
    assigned_mentor: Optional[str] = None

@dataclass
class MatchResult:
    mentee_id: str
    mentor_id: str
    score: float
    reasoning: str
    match_factors: Dict[str, float]

class MentorMenteeMatchingEngine:
    def __init__(self):
        """Initialize the rule-based matching engine."""
        self.mentors: Dict[str, Mentor] = {}
        self.mentees: Dict[str, Mentee] = {}
        self.match_history: List[MatchResult] = []
    
    def add_mentor(self, mentor: Mentor) -> None:
        """Add a mentor to the system."""
        self.mentors[mentor.id] = mentor
        logger.info(f"Added mentor: {mentor.name} ({mentor.id})")
    
    def add_mentee(self, mentee: Mentee) -> None:
        """Add a mentee to the system."""
        self.mentees[mentee.id] = mentee
        logger.info(f"Added mentee: {mentee.name} ({mentee.id})")
    
    def calculate_rule_based_score(self, mentor: Mentor, mentee: Mentee) -> Tuple[float, Dict[str, float]]:
        """Calculate compatibility score using rule-based logic."""
        factors = {}
        total_score = 0.0
        
        # Industry match (30% weight)
        industry_score = 0.0
        for industry in mentee.industry_preference:
            if mentor.industry == industry:
                industry_score = 1.0
                break
        factors['industry_match'] = industry_score
        total_score += industry_score * 0.30
        
        # Experience appropriateness (25% weight)
        experience_score = 0.0
        if mentor.experience_years >= 5:  # Minimum experience requirement
            if mentee.current_level == "beginner" and mentor.experience_years >= 3:
                experience_score = 1.0
            elif mentee.current_level == "intermediate" and mentor.experience_years >= 7:
                experience_score = 1.0
            elif mentee.current_level == "advanced" and mentor.experience_years >= 10:
                experience_score = 1.0
            else:
                experience_score = 0.7  # Partial match
        factors['experience_match'] = experience_score
        total_score += experience_score * 0.25
        
        # Skills overlap (20% weight)
        mentor_skills_lower = [skill.lower() for skill in mentor.skills]
        mentee_skills_lower = [skill.lower() for skill in mentee.skills_to_develop]
        
        skill_overlap = len(set(mentor_skills_lower) & set(mentee_skills_lower))
        max_skills = max(len(mentor.skills), len(mentee.skills_to_develop))
        skills_score = skill_overlap / max_skills if max_skills > 0 else 0
        factors['skills_overlap'] = skills_score
        total_score += skills_score * 0.20
        
        # Availability (15% weight)
        availability_score = 1.0 if mentor.available_slots > 0 else 0.0
        factors['availability'] = availability_score
        total_score += availability_score * 0.15
        
        # Level preference match (10% weight)
        level_match_score = 1.0 if mentee.current_level in mentor.preferred_mentee_level else 0.5
        factors['level_preference'] = level_match_score
        total_score += level_match_score * 0.10
        
        return total_score, factors
    
    
    def find_matches_for_mentee(self, mentee_id: str, top_k: int = 5) -> List[MatchResult]:
        """Find top mentor matches for a specific mentee using rule-based scoring."""
        if mentee_id not in self.mentees:
            raise ValueError(f"Mentee {mentee_id} not found")
        
        mentee = self.mentees[mentee_id]
        if mentee.assigned_mentor:
            logger.info(f"Mentee {mentee.name} already has assigned mentor")
            return []
        
        matches = []
        
        for mentor in self.mentors.values():
            if mentor.available_slots <= 0:
                continue
                
            # Calculate rule-based score
            rule_score, factors = self.calculate_rule_based_score(mentor, mentee)
            
            # Use rule-based score as final score
            final_score = rule_score
            reasoning = f"Rule-based matching. Industry match: {factors['industry_match']:.1f}, Experience fit: {factors['experience_match']:.1f}"
            
            match_result = MatchResult(
                mentee_id=mentee_id,
                mentor_id=mentor.id,
                score=final_score,
                reasoning=reasoning,
                match_factors=factors
            )
            
            matches.append(match_result)
        
        # Sort by score and return top k
        matches.sort(key=lambda x: x.score, reverse=True)
        return matches[:top_k]
    
    def assign_mentor(self, mentee_id: str, mentor_id: str, override: bool = False) -> bool:
        """Assign a mentor to a mentee."""
        if mentee_id not in self.mentees or mentor_id not in self.mentors:
            return False
        
        mentor = self.mentors[mentor_id]
        mentee = self.mentees[mentee_id]
        
        # Check if mentee already has a mentor
        if mentee.assigned_mentor and not override:
            logger.warning(f"Mentee {mentee.name} already has assigned mentor")
            return False
        
        # Check mentor availability
        if mentor.available_slots <= 0:
            logger.warning(f"Mentor {mentor.name} has no available slots")
            return False
        
        # Make assignment
        mentee.assigned_mentor = mentor_id
        mentor.current_mentees.append(mentee_id)
        
        logger.info(f"Successfully assigned {mentor.name} to {mentee.name}")
        return True
    
    def auto_match_all_mentees(self) -> Dict[str, MatchResult]:
        """Automatically match all unassigned mentees to best available mentors using rule-based scoring."""
        assignments = {}
        unassigned_mentees = [m for m in self.mentees.values() if not m.assigned_mentor]
        
        # Sort mentees by priority (could be by batch, goals, etc.)
        unassigned_mentees.sort(key=lambda m: m.batch)
        
        for mentee in unassigned_mentees:
            matches = self.find_matches_for_mentee(mentee.id, top_k=1)
            
            if matches and matches[0].score > 0.3:  # Minimum threshold
                best_match = matches[0]
                if self.assign_mentor(mentee.id, best_match.mentor_id):
                    assignments[mentee.id] = best_match
                    self.match_history.append(best_match)
                    logger.info(f"Auto-assigned: {mentee.name} -> {self.mentors[best_match.mentor_id].name} (Score: {best_match.score:.3f})")
            else:
                logger.warning(f"No suitable mentor found for {mentee.name}")
        
        return assignments
    
    def get_matching_report(self) -> Dict:
        """Generate a comprehensive matching report."""
        total_mentees = len(self.mentees)
        assigned_mentees = len([m for m in self.mentees.values() if m.assigned_mentor])
        total_mentors = len(self.mentors)
        active_mentors = len([m for m in self.mentors.values() if len(m.current_mentees) > 0])
        
        return {
            "summary": {
                "total_mentees": total_mentees,
                "assigned_mentees": assigned_mentees,
                "assignment_rate": assigned_mentees / total_mentees if total_mentees > 0 else 0,
                "total_mentors": total_mentors,
                "active_mentors": active_mentors,
                "utilization_rate": active_mentors / total_mentors if total_mentors > 0 else 0
            },
            "recent_matches": [asdict(match) for match in self.match_history[-10:]],
            "mentor_utilization": {
                mentor.name: {
                    "current_mentees": len(mentor.current_mentees),
                    "capacity": mentor.max_mentees,
                    "utilization": len(mentor.current_mentees) / mentor.max_mentees
                }
                for mentor in self.mentors.values()
            }
        }

# Example usage and testing
def create_sample_data() -> MentorMenteeMatchingEngine:
    """Create sample data for testing the matching engine."""
    # Initialize the rule-based matching engine
    engine = MentorMenteeMatchingEngine()
    
    # Add sample mentors
    mentors_data = [
        {
            "id": "M001",
            "name": "Sarah Chen",
            "designation": "Senior Software Engineer",
            "industry": IndustryType.TECHNOLOGY,
            "experience_years": 8,
            "skills": ["Python", "Machine Learning", "System Design", "Leadership"],
            "availability": True,
            "max_mentees": 3,
            "current_mentees": [],
            "preferred_mentee_level": ["beginner", "intermediate"],
            "location": "San Francisco",
            "bio": "Passionate about AI/ML and helping junior developers grow their careers"
        },
        {
            "id": "M002", 
            "name": "Robert Johnson",
            "designation": "VP of Finance",
            "industry": IndustryType.FINANCE,
            "experience_years": 15,
            "skills": ["Financial Analysis", "Investment Strategy", "Risk Management", "Team Leadership"],
            "availability": True,
            "max_mentees": 2,
            "current_mentees": [],
            "preferred_mentee_level": ["intermediate", "advanced"],
            "location": "New York",
            "bio": "Expert in corporate finance with experience in Fortune 500 companies"
        }
    ]
    
    for mentor_data in mentors_data:
        mentor = Mentor(**mentor_data)
        engine.add_mentor(mentor)
    
    # Add sample mentees
    mentees_data = [
        {
            "id": "ME001",
            "name": "Alex Kumar",
            "batch": "2024-A",
            "industry_preference": [IndustryType.TECHNOLOGY],
            "career_goals": ["Become a machine learning engineer", "Learn system design"],
            "current_level": "beginner",
            "skills_to_develop": ["Python", "Machine Learning", "Data Structures"],
            "location": "Remote",
            "background": "Computer Science graduate, 6 months experience",
            "specific_requirements": "Need guidance on ML career path"
        },
        {
            "id": "ME002",
            "name": "Maria Rodriguez", 
            "batch": "2024-A",
            "industry_preference": [IndustryType.FINANCE, IndustryType.CONSULTING],
            "career_goals": ["Transition to investment banking", "Develop financial modeling skills"],
            "current_level": "intermediate",
            "skills_to_develop": ["Financial Analysis", "Excel Modeling", "Investment Strategy"],
            "location": "Chicago",
            "background": "MBA, 2 years in corporate finance",
            "specific_requirements": "Want to break into investment banking"
        }
    ]
    
    for mentee_data in mentees_data:
        mentee = Mentee(**mentee_data)
        engine.add_mentee(mentee)
    
    return engine

# Demo function
def run_matching_demo():
    """Run a demonstration of the matching engine."""
    print("🎯 Mentor-Mentee Matching Engine Demo")
    print("=" * 50)
    
    # Create engine with sample data
    engine = create_sample_data()
    
    # Show initial state
    print(f"📊 Initial State:")
    print(f"   Mentors: {len(engine.mentors)}")
    print(f"   Mentees: {len(engine.mentees)}")
    print()
    
    # Find matches for a specific mentee
    print("🔍 Finding matches for Alex Kumar (ME001):")
    matches = engine.find_matches_for_mentee("ME001")  # Rule-based matching
    
    for i, match in enumerate(matches, 1):
        mentor = engine.mentors[match.mentor_id]
        print(f"   {i}. {mentor.name} (Score: {match.score:.3f})")
        print(f"      Reasoning: {match.reasoning}")
        print()
    
    # Auto-match all mentees
    print("🤖 Auto-matching all mentees...")
    assignments = engine.auto_match_all_mentees()
    
    print(f"✅ Successfully matched {len(assignments)} mentees")
    for mentee_id, match in assignments.items():
        mentee = engine.mentees[mentee_id]
        mentor = engine.mentors[match.mentor_id]
        print(f"   {mentee.name} ➜ {mentor.name} (Score: {match.score:.3f})")
    
    print()
    
    # Generate report
    print("📈 Matching Report:")
    report = engine.get_matching_report()
    summary = report["summary"]
    print(f"   Assignment Rate: {summary['assignment_rate']:.1%}")
    print(f"   Mentor Utilization: {summary['utilization_rate']:.1%}")

if __name__ == "__main__":
    run_matching_demo()
