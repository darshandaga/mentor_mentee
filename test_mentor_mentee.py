"""
Test file for the Mentor-Mentee Matching Engine
This file contains multiple test scenarios to demonstrate the matching system's capabilities.
"""

from mentor_mentee import (
    MentorMenteeMatchingEngine, 
    Mentor, 
    Mentee, 
    IndustryType, 
    MatchResult
)
import json

def test_scenario_1_perfect_matches():
    """Test scenario with perfect mentor-mentee matches."""
    print("=" * 60)
    print("🧪 TEST SCENARIO 1: Perfect Matches")
    print("=" * 60)
    
    engine = MentorMenteeMatchingEngine()
    
    # Add mentors with diverse backgrounds
    mentors = [
        Mentor(
            id="M001",
            name="Dr. Sarah Chen",
            designation="Senior AI Research Scientist",
            industry=IndustryType.TECHNOLOGY,
            experience_years=12,
            skills=["Python", "Machine Learning", "Deep Learning", "Research", "Mentoring"],
            availability=True,
            max_mentees=2,
            current_mentees=[],
            preferred_mentee_level=["beginner", "intermediate"],
            location="San Francisco",
            bio="PhD in Computer Science, 12+ years in AI/ML research at top tech companies"
        ),
        Mentor(
            id="M002",
            name="Michael Rodriguez",
            designation="Investment Banking VP",
            industry=IndustryType.FINANCE,
            experience_years=15,
            skills=["Financial Modeling", "Investment Analysis", "Risk Management", "Leadership"],
            availability=True,
            max_mentees=3,
            current_mentees=[],
            preferred_mentee_level=["intermediate", "advanced"],
            location="New York",
            bio="15 years in investment banking, specialized in M&A and corporate finance"
        ),
        Mentor(
            id="M003",
            name="Dr. Emily Watson",
            designation="Healthcare Operations Director",
            industry=IndustryType.HEALTHCARE,
            experience_years=10,
            skills=["Healthcare Management", "Operations", "Strategy", "Team Leadership"],
            availability=True,
            max_mentees=2,
            current_mentees=[],
            preferred_mentee_level=["beginner", "intermediate", "advanced"],
            location="Boston",
            bio="Healthcare operations expert with experience in hospital management"
        )
    ]
    
    for mentor in mentors:
        engine.add_mentor(mentor)
    
    # Add mentees with matching profiles
    mentees = [
        Mentee(
            id="ME001",
            name="Alex Kumar",
            batch="2024-A",
            industry_preference=[IndustryType.TECHNOLOGY],
            career_goals=["Become an AI researcher", "Publish research papers"],
            current_level="beginner",
            skills_to_develop=["Python", "Machine Learning", "Research Methodology"],
            location="Remote",
            background="Computer Science graduate, interested in AI research",
            specific_requirements="Need guidance on transitioning from software development to AI research"
        ),
        Mentee(
            id="ME002",
            name="Jessica Park",
            batch="2024-A",
            industry_preference=[IndustryType.FINANCE],
            career_goals=["Break into investment banking", "Learn financial modeling"],
            current_level="intermediate",
            skills_to_develop=["Financial Modeling", "Investment Analysis", "Excel"],
            location="New York",
            background="MBA graduate with 2 years in corporate finance",
            specific_requirements="Want to transition to investment banking from corporate finance"
        ),
        Mentee(
            id="ME003",
            name="David Thompson",
            batch="2024-B",
            industry_preference=[IndustryType.HEALTHCARE],
            career_goals=["Healthcare administration", "Hospital management"],
            current_level="beginner",
            skills_to_develop=["Healthcare Management", "Operations", "Leadership"],
            location="Boston",
            background="Healthcare degree, new to management roles",
            specific_requirements="Need guidance on healthcare operations and management"
        )
    ]
    
    for mentee in mentees:
        engine.add_mentee(mentee)
    
    # Test individual matching
    print(f"📊 Initial State: {len(engine.mentors)} mentors, {len(engine.mentees)} mentees\n")
    
    for mentee in mentees:
        print(f"🔍 Finding matches for {mentee.name}:")
        matches = engine.find_matches_for_mentee(mentee.id)
        
        for i, match in enumerate(matches, 1):
            mentor = engine.mentors[match.mentor_id]
            print(f"   {i}. {mentor.name} (Score: {match.score:.3f})")
            print(f"      Reasoning: {match.reasoning}")
            print(f"      Factors: {match.match_factors}")
        print()
    
    # Auto-match all
    print("🤖 Auto-matching all mentees...")
    assignments = engine.auto_match_all_mentees()
    
    print(f"✅ Successfully matched {len(assignments)} mentees")
    for mentee_id, match in assignments.items():
        mentee = engine.mentees[mentee_id]
        mentor = engine.mentors[match.mentor_id]
        print(f"   {mentee.name} ➜ {mentor.name} (Score: {match.score:.3f})")
    
    # Generate report
    report = engine.get_matching_report()
    print(f"\n📈 Final Report:")
    print(f"   Assignment Rate: {report['summary']['assignment_rate']:.1%}")
    print(f"   Mentor Utilization: {report['summary']['utilization_rate']:.1%}")
    print()

def test_scenario_2_skill_mismatch():
    """Test scenario with skill mismatches to see how the system handles them."""
    print("=" * 60)
    print("🧪 TEST SCENARIO 2: Skill Mismatches")
    print("=" * 60)
    
    engine = MentorMenteeMatchingEngine()
    
    # Add mentors with specific skill sets
    mentors = [
        Mentor(
            id="M101",
            name="Lisa Zhang",
            designation="Marketing Director",
            industry=IndustryType.MARKETING,
            experience_years=8,
            skills=["Digital Marketing", "Brand Strategy", "Social Media", "Analytics"],
            availability=True,
            max_mentees=2,
            current_mentees=[],
            preferred_mentee_level=["beginner", "intermediate"],
            location="Los Angeles",
            bio="Marketing expert with focus on digital strategies"
        ),
        Mentor(
            id="M102",
            name="Robert Kim",
            designation="Manufacturing Engineer",
            industry=IndustryType.MANUFACTURING,
            experience_years=12,
            skills=["Process Optimization", "Quality Control", "Lean Manufacturing", "Project Management"],
            availability=True,
            max_mentees=1,
            current_mentees=[],
            preferred_mentee_level=["intermediate", "advanced"],
            location="Detroit",
            bio="Manufacturing engineering expert with lean methodology expertise"
        )
    ]
    
    for mentor in mentors:
        engine.add_mentor(mentor)
    
    # Add mentees with different skill requirements
    mentees = [
        Mentee(
            id="ME101",
            name="Tom Wilson",
            batch="2024-C",
            industry_preference=[IndustryType.TECHNOLOGY, IndustryType.FINANCE],
            career_goals=["Software development", "Fintech"],
            current_level="beginner",
            skills_to_develop=["Python", "JavaScript", "Database Design"],
            location="Remote",
            background="Recent bootcamp graduate",
            specific_requirements="Need technical mentorship for software development"
        ),
        Mentee(
            id="ME102",
            name="Anna Rodriguez",
            batch="2024-C",
            industry_preference=[IndustryType.MARKETING],
            career_goals=["Digital marketing specialist", "Content strategy"],
            current_level="beginner",
            skills_to_develop=["Digital Marketing", "Content Creation", "SEO"],
            location="Los Angeles",
            background="Liberal arts graduate transitioning to marketing",
            specific_requirements="Need guidance on digital marketing career path"
        )
    ]
    
    for mentee in mentees:
        engine.add_mentee(mentee)
    
    print(f"📊 Initial State: {len(engine.mentors)} mentors, {len(engine.mentees)} mentees\n")
    
    # Test matching with mismatched skills
    for mentee in mentees:
        print(f"🔍 Finding matches for {mentee.name}:")
        matches = engine.find_matches_for_mentee(mentee.id)
        
        if matches:
            for i, match in enumerate(matches, 1):
                mentor = engine.mentors[match.mentor_id]
                print(f"   {i}. {mentor.name} (Score: {match.score:.3f})")
                print(f"      Reasoning: {match.reasoning}")
                print(f"      Industry Match: {match.match_factors['industry_match']:.1f}")
                print(f"      Skills Overlap: {match.match_factors['skills_overlap']:.1f}")
        else:
            print("   No matches found!")
        print()
    
    # Auto-match
    assignments = engine.auto_match_all_mentees()
    print(f"🤖 Auto-matching results: {len(assignments)} successful matches")
    
    for mentee_id, match in assignments.items():
        mentee = engine.mentees[mentee_id]
        mentor = engine.mentors[match.mentor_id]
        print(f"   {mentee.name} ➜ {mentor.name} (Score: {match.score:.3f})")
    
    # Show unmatched mentees
    unmatched = [m for m in engine.mentees.values() if not m.assigned_mentor]
    if unmatched:
        print(f"\n❌ Unmatched mentees ({len(unmatched)}):")
        for mentee in unmatched:
            print(f"   - {mentee.name} (looking for {[ind.value for ind in mentee.industry_preference]})")
    print()

def test_scenario_3_capacity_constraints():
    """Test scenario with limited mentor capacity."""
    print("=" * 60)
    print("🧪 TEST SCENARIO 3: Capacity Constraints")
    print("=" * 60)
    
    engine = MentorMenteeMatchingEngine()
    
    # Add one mentor with limited capacity
    mentor = Mentor(
        id="M201",
        name="Jennifer Adams",
        designation="Senior Consultant",
        industry=IndustryType.CONSULTING,
        experience_years=10,
        skills=["Strategy", "Problem Solving", "Client Management", "Leadership"],
        availability=True,
        max_mentees=1,  # Limited capacity
        current_mentees=[],
        preferred_mentee_level=["beginner", "intermediate", "advanced"],
        location="Chicago",
        bio="Management consultant with expertise in strategy and operations"
    )
    
    engine.add_mentor(mentor)
    
    # Add multiple mentees competing for the same mentor
    mentees = [
        Mentee(
            id="ME201",
            name="Chris Johnson",
            batch="2024-D",
            industry_preference=[IndustryType.CONSULTING],
            career_goals=["Management consulting", "Strategy work"],
            current_level="intermediate",
            skills_to_develop=["Strategy", "Problem Solving", "Case Studies"],
            location="Chicago",
            background="MBA student interested in consulting",
            specific_requirements="Need guidance on consulting career and case interview prep"
        ),
        Mentee(
            id="ME202",
            name="Maria Santos",
            batch="2024-D",
            industry_preference=[IndustryType.CONSULTING],
            career_goals=["Strategy consulting", "Client management"],
            current_level="beginner",
            skills_to_develop=["Strategy", "Client Management", "Presentation Skills"],
            location="Remote",
            background="Business graduate new to consulting",
            specific_requirements="Need mentorship on consulting fundamentals"
        ),
        Mentee(
            id="ME203",
            name="Kevin Lee",
            batch="2024-D",
            industry_preference=[IndustryType.CONSULTING],
            career_goals=["Operations consulting", "Process improvement"],
            current_level="advanced",
            skills_to_develop=["Strategy", "Operations", "Leadership"],
            location="Chicago",
            background="3 years experience, looking to advance in consulting",
            specific_requirements="Need senior-level mentorship for career advancement"
        )
    ]
    
    for mentee in mentees:
        engine.add_mentee(mentee)
    
    print(f"📊 Initial State: {len(engine.mentors)} mentor, {len(engine.mentees)} mentees")
    print(f"   Mentor capacity: {mentor.max_mentees} mentee(s)\n")
    
    # Show all potential matches
    for mentee in mentees:
        print(f"🔍 Potential matches for {mentee.name}:")
        matches = engine.find_matches_for_mentee(mentee.id)
        
        for i, match in enumerate(matches, 1):
            mentor_match = engine.mentors[match.mentor_id]
            print(f"   {i}. {mentor_match.name} (Score: {match.score:.3f})")
            print(f"      Available slots: {mentor_match.available_slots}")
        print()
    
    # Auto-match and see who gets the mentor
    print("🤖 Auto-matching with capacity constraints...")
    assignments = engine.auto_match_all_mentees()
    
    print(f"✅ Successfully matched {len(assignments)} out of {len(mentees)} mentees")
    for mentee_id, match in assignments.items():
        mentee = engine.mentees[mentee_id]
        mentor_match = engine.mentors[match.mentor_id]
        print(f"   {mentee.name} ➜ {mentor_match.name} (Score: {match.score:.3f})")
    
    # Show who didn't get matched
    unmatched = [m for m in engine.mentees.values() if not m.assigned_mentor]
    if unmatched:
        print(f"\n❌ Unmatched mentees due to capacity constraints:")
        for mentee in unmatched:
            print(f"   - {mentee.name} ({mentee.current_level} level)")
    
    print(f"\n📈 Mentor utilization: {mentor.max_mentees - mentor.available_slots}/{mentor.max_mentees}")
    print()

def test_scenario_4_cross_industry_matching():
    """Test scenario with cross-industry preferences."""
    print("=" * 60)
    print("🧪 TEST SCENARIO 4: Cross-Industry Matching")
    print("=" * 60)
    
    engine = MentorMenteeMatchingEngine()
    
    # Add mentors from different industries
    mentors = [
        Mentor(
            id="M301",
            name="Dr. Amanda Foster",
            designation="EdTech Product Manager",
            industry=IndustryType.EDUCATION,
            experience_years=7,
            skills=["Product Management", "Education Technology", "User Research", "Agile"],
            availability=True,
            max_mentees=2,
            current_mentees=[],
            preferred_mentee_level=["beginner", "intermediate"],
            location="Austin",
            bio="Product manager specializing in educational technology solutions"
        ),
        Mentor(
            id="M302",
            name="Carlos Mendez",
            designation="FinTech Startup Founder",
            industry=IndustryType.FINANCE,
            experience_years=9,
            skills=["Entrepreneurship", "Financial Technology", "Product Development", "Leadership"],
            availability=True,
            max_mentees=1,
            current_mentees=[],
            preferred_mentee_level=["intermediate", "advanced"],
            location="Miami",
            bio="Serial entrepreneur with successful exits in fintech space"
        )
    ]
    
    for mentor in mentors:
        engine.add_mentor(mentor)
    
    # Add mentees with multiple industry preferences
    mentees = [
        Mentee(
            id="ME301",
            name="Rachel Green",
            batch="2024-E",
            industry_preference=[IndustryType.TECHNOLOGY, IndustryType.EDUCATION, IndustryType.FINANCE],
            career_goals=["Product management", "EdTech innovation", "Career transition"],
            current_level="intermediate",
            skills_to_develop=["Product Management", "User Research", "Strategy"],
            location="Remote",
            background="5 years in traditional education, transitioning to tech",
            specific_requirements="Need guidance on transitioning from education to tech product management"
        ),
        Mentee(
            id="ME302",
            name="James Wright",
            batch="2024-E",
            industry_preference=[IndustryType.FINANCE, IndustryType.TECHNOLOGY],
            career_goals=["FinTech entrepreneurship", "Startup founding"],
            current_level="advanced",
            skills_to_develop=["Entrepreneurship", "Financial Technology", "Leadership"],
            location="Miami",
            background="Senior software engineer interested in starting fintech company",
            specific_requirements="Need mentorship on fintech entrepreneurship and startup strategy"
        )
    ]
    
    for mentee in mentees:
        engine.add_mentee(mentee)
    
    print(f"📊 Initial State: {len(engine.mentors)} mentors, {len(engine.mentees)} mentees\n")
    
    # Show matching across industries
    for mentee in mentees:
        print(f"🔍 Cross-industry matches for {mentee.name}:")
        print(f"   Industry preferences: {[ind.value for ind in mentee.industry_preference]}")
        matches = engine.find_matches_for_mentee(mentee.id)
        
        for i, match in enumerate(matches, 1):
            mentor_match = engine.mentors[match.mentor_id]
            print(f"   {i}. {mentor_match.name} ({mentor_match.industry.value}) - Score: {match.score:.3f}")
            print(f"      Industry match: {match.match_factors['industry_match']:.1f}")
            print(f"      Skills overlap: {match.match_factors['skills_overlap']:.1f}")
        print()
    
    # Auto-match
    assignments = engine.auto_match_all_mentees()
    print(f"🤖 Cross-industry matching results:")
    
    for mentee_id, match in assignments.items():
        mentee = engine.mentees[mentee_id]
        mentor_match = engine.mentors[match.mentor_id]
        print(f"   {mentee.name} ➜ {mentor_match.name}")
        print(f"   ({[ind.value for ind in mentee.industry_preference]} → {mentor_match.industry.value})")
        print(f"   Score: {match.score:.3f}")
        print()

def run_all_tests():
    """Run all test scenarios."""
    print("🚀 MENTOR-MENTEE MATCHING ENGINE - COMPREHENSIVE TESTS")
    print("=" * 80)
    
    test_scenario_1_perfect_matches()
    test_scenario_2_skill_mismatch()
    test_scenario_3_capacity_constraints()
    test_scenario_4_cross_industry_matching()
    
    print("=" * 80)
    print("✅ ALL TESTS COMPLETED")
    print("=" * 80)

if __name__ == "__main__":
    run_all_tests()
