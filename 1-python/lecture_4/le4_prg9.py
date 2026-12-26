# Perform the following operations:
# • Display the combined unique skills.
# • Display the candidate's matching skills.
# • Calculate the number of matching skills.
# • Calculate the skill-matching percentage.
# • Display "Shortlisted" if the matching percentage is at least 75%; otherwise, display "Not Shortlisted".
required_skills = {"Python", "SQL", "Git", "Machine Learning"}
candidate_skills = {"Python", "Git", "HTML", "CSS"}
print(required_skills.union(candidate_skills))
print(required_skills.intersection(candidate_skills))
a=required_skills.intersection(candidate_skills)
matching=len(a)
percentage=matching/len(required_skills)*100
print(percentage)
if percentage>=75:
    print("shortlisted")
else:
    print("not shortlisted")