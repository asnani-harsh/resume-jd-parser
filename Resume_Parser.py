# JOB DESCRIPTION PARSING USING LLM
import os
import time
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field   

load_dotenv()
my_api_key = os.getenv("Groq_API_KEY")

if not my_api_key:      
    raise ValueError("API key not found. Please set the Groq_API_KEY environment variable.")                

client = Groq(api_key=my_api_key)
model="openai/gpt-oss-20b"

job_description = """
Requisition ID
R0139595
Time Type
Full time
The Company

PayPal has been revolutionizing commerce globally for more than 25 years. Creating innovative experiences that make moving money, selling, and shopping simple, personalized, and secure, PayPal empowers consumers and businesses in approximately 200 markets to join and thrive in the global economy. 

We operate a global, two-sided network at scale that connects hundreds of millions of merchants and consumers. We help merchants and consumers connect, transact, and complete payments, whether they are online or in person. PayPal is more than a connection to third-party payment networks. We provide proprietary payment solutions accepted by merchants that enable the completion of payments on our platform on behalf of our customers.

We offer our customers the flexibility to use their accounts to purchase and receive payments for goods and services, as well as the ability to transfer and withdraw funds. We enable consumers to exchange funds more safely with merchants using a variety of funding sources, which may include a bank account, a PayPal or Venmo account balance, PayPal and Venmo branded credit products, a credit card, a debit card, certain cryptocurrencies, or other stored value products such as gift cards, and eligible credit card rewards.  Our PayPal, Venmo, and Xoom products also make it safer and simpler for friends and family to transfer funds to each other. We offer merchants an end-to-end payments solution that provides authorization and settlement capabilities, as well as instant access to funds and payouts. We also help merchants connect with their customers, process exchanges and returns, and manage risk. We enable consumers to engage in cross-border shopping and merchants to extend their global reach while reducing the complexity and friction involved in enabling cross-border trade. 

Our beliefs are the foundation for how we conduct business every day.  We live each day guided by our core values of Inclusion, Innovation, Collaboration, and Wellness. Together, our values ensure that we work together as one global team with our customers at the center of everything we do – and they push us to ensure we take care of ourselves, each other, and our communities.

Job Summary:

This job implements tasks within the Software Development Lifecycle (SDLC), follows internal conventions and procedures, makes technical decisions, collaborates with peers and project leads, and contributes to code and design reviews.
Job Description:

Essential Responsibilities:

Implements tasks within the Software Development Lifecycle (SDLC), receiving structure and oversight from more experienced staff
Follows well-established internal conventions and standard procedures
Understands internal standards & processes an applies them to make technical decisions
Collaborates with peers, manager, and project lead to gain understanding of tasks and review solutions
May contribute to code & design reviews
Minimum Qualifications:

1+ years relevant experience and a Bachelor’s degree OR Any equivalent combination of education and experience.
Additional Responsibilities & Preferred Qualifications:

Subsidiary:

PayPal
Travel Percent:

0

PayPal does not charge candidates any fees for courses, applications, resume reviews, interviews, background checks, or onboarding. When making an application directly, we will never ask you to share passwords, one-time passcodes (OTP), or verification codes.  Any such request is a red flag and likely part of a scam. All communication regarding your application will come from official PayPal email domains. If you suspect fraudulent activity, please report it immediately.  To learn more about how to identify and avoid recruitment fraud please visit https://careers.pypl.com/contact-us. 


For the majority of employees, PayPal's balanced hybrid work model offers 3 days in the office for effective in-person collaboration and 2 days at your choice of either the PayPal office or your home workspace, ensuring that you equally have the benefits and conveniences of both locations.


Our Benefits:

At PayPal, we’re committed to building an equitable and inclusive global economy. And we can’t do this without our most important asset-you. That’s why we offer comprehensive, choice-based programs, to support all aspects of personal wellbeing—physical, emotional, and financial—delivering meaningful value where it matters most. We strive to create a flexible, balanced work culture with a holistic approach to benefits, including generous paid time off, healthcare coverage for you and your family, and resources to create financial security and support your mental health.


Who We Are:

Click Here to learn more about our culture and community.


Commitment to Diversity and Inclusion 

PayPal provides equal employment opportunity (EEO) to all persons regardless of age, color, national origin, citizenship status, physical or mental disability, race, religion, creed, gender, sex, pregnancy, sexual orientation, gender identity and/or expression, genetic information, marital status, status with regard to public assistance, veteran status, or any other characteristic protected by federal, state, or local law.  In addition, PayPal will provide reasonable accommodations for qualified individuals with disabilities.  If you are unable to submit an application because of incompatible assistive technology or a disability, please contact us by submitting a contact from here.


Belonging at PayPal: 

Our employees are central to advancing our mission, and we strive to create an environment where everyone can do their best work with a sense of purpose and belonging. Belonging at PayPal means creating a workplace with a sense of acceptance and security where all employees feel included and valued. We are proud to have a diverse workforce reflective of the merchants, consumers, and communities that we serve, and we continue to take tangible actions to cultivate inclusivity and belonging at PayPal.


Any general requests for consideration of your skills, please Join our Talent Community.


We know the confidence gap and imposter syndrome can get in the way of meeting spectacular candidates. Please don’t hesitate to apply.

"""

class JobD(BaseModel):
    role: str
    required_skills: list[str]
    preferred_skills: list[str]
    minimum_experience: float | None
    education_requirements: list[str]
    responsibilities: list[str]


jobd_schema = JobD.model_json_schema()

system_prompt = f"""
You are an expert HR assistant.

Your job is to analyze job descriptions and extract
structured information from them.

Return ONLY valid JSON matching this schema:

{jobd_schema}
IMPORTANT:
Do NOT return the schema itself.
Do NOT return fields like "properties", "title" or "type".
Fill the schema with actual information extracted from the job description.

If minimum experience is not mentioned, return null.
If information for a list is missing, return an empty list.
Do not invent information.
"""

user_prompt = f"""
Analyze the following job description:

{job_description}
"""
# this is for to tell llm how to behave
message_system = {
    "role": "system",
    "content": system_prompt
}
# this is to tell llm what his user is saying
message_user = {
    "role": "user",
    "content": user_prompt
}   

response_format = {
    "type": "json_object",
}

messages = [message_system, message_user]
response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)

answer = response.choices[0].message.content
raw_json = answer


import json
job_data=json.loads(raw_json)

job=JobD(**job_data)

print(job.minimum_experience)

print(job.education_requirements)


# RESUME PARSING USING LLM
class MatchResult(BaseModel):
    score: float
    details: dict

class Experience(BaseModel):
    company: str | None=None
    role: str | None=None
    duration: str | None=None
    description: str | None=None
    skills_used: list[str] =[]

class Resume(BaseModel):
    name: str | None=None
    email: str | None=None
    phone: str | None=None
    total_experience_years: float | None=None
    skills: list[str] =[]
    experiences: list[Experience] =[]
    education: list[str] =[]
    projects: list[str] =[]
    certifications: list[str] =[]

resume_schema = Resume.model_json_schema()

def final_score(job,resume):
    match_schema=MatchResult.model_json_schema()
    prompt=f"""
    You are an HR recruiter.

    Compare the candidate's resume with the job description.

    JOB DESCRIPTION:
    {job.model_dump_json(indent=2)}

    CANDIDATE RESUME:
    {resume.model_dump_json(indent=2)}
    Return JSON matching this schema:

    {match_schema}

    Give me:

    1. Candidate name
    2. Matching skills
    3. Missing important skills
    4. Whether experience requirement is met
    5. Overall match percentage from 0 to 100
    6. A short final verdict

    Keep the response concise and easy to read.
    """
    message={
    "role": "user",
    "content": prompt
    }
    messages=[message]
    response_format={
        "type": "json_object",
    }
    response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)
    answer=response.choices[0].message.content
    return MatchResult(**json.loads(answer))

def parse_resume(resume_text):
    system_prompt = f"""
    You are an expert resume parser.

    Extract information from the resume based on its meaning,
    not only based on exact section headings.

    Different resumes may use different headings.

    For example:
    - Experience
    - Professional Experience
    - Work History
    - Employment
    - Internships

    These may all contain relevant experience.

    Skills may also appear in the skills section, work experience,
    internships or projects.

    Return ONLY valid JSON matching this schema:

    {resume_schema}

    Important rules:

    1. Do not invent information.
    2. If a value is not available, return null.
    3. If a list has no information, return an empty list.
    4. Include internships inside experiences.
    5. Extract skills mentioned across the entire resume.
    """
    user_prompt = f"""
    Parse the following resume:

    {resume_text}
    """
    message_system={
        "role" : "system",
        "content" : system_prompt
    }
    message_user={
        "role" : "user",
        "content" : user_prompt
    }
    messages=[message_system, message_user]
    response_format={
        "type": "json_object"
    }
    response=client.chat.completions.create(model=model, messages=messages, response_format=response_format)
    raw_output = response.choices[0].message.content
    data = json.loads(raw_output)
    resume = Resume(**data)
    return resume


from pypdf import PdfReader
from docx import Document

def read_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text

def read_docx(file_path):
    doc = Document(file_path)
    text = ""
    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n"

    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                text += cell.text + "\n"
    return text

def read_resume(file_path):
    if file_path.suffix.lower() == ".pdf":
        return read_pdf(file_path)
    elif file_path.suffix.lower() == ".docx":
        return read_docx(file_path) 
    else:
        return None



# lets do it now
resume_folder=Path("resumes")
all_results=[]
for file_path in resume_folder.iterdir():
    if file_path.suffix.lower() not in [".pdf", ".docx"]:
        continue
    print("\nProcessing resume:", file_path.name)
    resume_text = read_resume(file_path)
    parsed_resume = parse_resume(resume_text)
    time.sleep(5)  # To avoid hitting rate limits or denial of service attacks  isliye systems mei rate limiting ka use hota hai taki system overload na ho jaye aur denial of service attack na ho jaye. isliye humne 5 second ka delay lagaya hai.
    result=final_score(job, parsed_resume)
    time.sleep(5)  # To avoid hitting rate limits or denial of service attacks  isliye systems mei rate limiting ka use hota hai taki system overload na ho jaye aur denial of service attack na ho jaye. isliye humne 5 second ka delay lagaya hai.
    print(f"Score: {result.score}, Details: {result.details}")
    all_results.append({
        "name": parsed_resume.name,
        "score": result.score,
        "details": result.details
    })

all_results.sort(
    key=lambda candidate: candidate["score"],
    reverse=True
)
top_2=all_results[:2]
worst_2=all_results[-2:]

print("\nTop 2 candidates:")
for candidate in top_2:
    print(f"Name: {candidate['name']}, Score: {candidate['score']}, Details: {candidate['details']}")

print("\nWorst 2 candidates:")
for candidate in worst_2:
    print(f"Name: {candidate['name']}, Score: {candidate['score']}, Details: {candidate['details']}")
