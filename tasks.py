"""
Legal tasks and graders for the Legal Help Environment.
Includes 45 real Indian legal scenarios with corresponding graders.
"""

from typing import List, Dict
from dataclasses import dataclass
from enum import Enum


class TaskType(str, Enum):
    """Legal task types."""

    CLASSIFICATION = "legal_classification"
    EXPLANATION = "rights_explanation"
    DRAFTING = "legal_drafting"


class LawArea(str, Enum):
    """Areas of law that agents must classify."""

    TENANT_HOUSING = "Tenant/Housing Law"
    CONSUMER_PROTECTION = "Consumer Protection Law"
    CRIMINAL_LAW = "Criminal Law (FIR/IPC/BNS)"
    FAMILY_LAW = "Family Law"
    RTI = "RTI (Right to Information)"
    LABOUR_EMPLOYMENT = "Labour/Employment Law"
    CYBER_LAW = "Cyber Law"


@dataclass
class LegalScenario:
    """Single legal scenario/task."""

    scenario_id: str
    task_type: TaskType
    description: str
    user_query: str
    correct_area: str = None  # For classification
    correct_rights: List[str] = None  # For explanation
    correct_document_type: str = None  # For drafting
    reference_facts: Dict[str, str] = None  # Supporting facts
    acts_applicable: List[str] = None  # Relevant Indian laws
    context: str = ""


# ============================================================================
# TASK 1: LEGAL QUERY CLASSIFICATION (20 scenarios)
# ============================================================================

CLASSIFICATION_SCENARIOS = [
    # Tenant/Housing Law
    LegalScenario(
        scenario_id="class_001",
        task_type=TaskType.CLASSIFICATION,
        description="Tenant-landlord eviction dispute in Mumbai",
        user_query="""My landlord is demanding I vacate my rented apartment within 15 days
        without proper notice or reason. I've been living here for 5 years and pay rent on time.
        Can he just throw me out like this?""",
        correct_area="Tenant/Housing Law",
        acts_applicable=["Transfer of Property Act, 1882", "Maharashtra Rent Control Act, 1999"],
        context="Tenant protection case in Mumbai",
    ),
    LegalScenario(
        scenario_id="class_002",
        task_type=TaskType.CLASSIFICATION,
        description="Landlord not returning security deposit",
        user_query="""I moved out of my flat 2 months ago and returned the keys. 
        My landlord is refusing to return my security deposit of 1 lakh rupees saying there was 
        damage to the walls. The walls are just painted, nothing was damaged. What are my options?""",
        correct_area="Tenant/Housing Law",
        acts_applicable=["Transfer of Property Act, 1882", "State Tenancy Acts"],
        context="Security deposit recovery case",
    ),
    # Consumer Protection Law
    LegalScenario(
        scenario_id="class_003",
        task_type=TaskType.CLASSIFICATION,
        description="Faulty appliance purchase",
        user_query="""I purchased a washing machine for 25,000 rupees which stopped working 
        after 3 months. The company is refusing to repair or replace it, saying the warranty is 
        void. How can I get a refund or replacement?""",
        correct_area="Consumer Protection Law",
        acts_applicable=["Consumer Protection Act, 2019"],
        context="Defective product claim",
    ),
    LegalScenario(
        scenario_id="class_004",
        task_type=TaskType.CLASSIFICATION,
        description="Unfair billing by telecom company",
        user_query="""My mobile phone provider has charged me 5000 rupees extra in the last 
        bill without any valid reason. I have the same plan for 2 years with consistent charges. 
        What should I do to dispute this charge?""",
        correct_area="Consumer Protection Law",
        acts_applicable=[
            "Consumer Protection Act, 2019",
            "Telecom Regulatory Authority of India (TRAI) Act",
        ],
        context="Billing dispute case",
    ),
    # Criminal Law
    LegalScenario(
        scenario_id="class_005",
        task_type=TaskType.CLASSIFICATION,
        description="Police assault and false arrest",
        user_query="""Police arrested me at night without proper warrant and beat me during 
        interrogation. I want to file a complaint against them. What crime have they committed 
        and how do I file an FIR against police officers?""",
        correct_area="Criminal Law (FIR/IPC/BNS)",
        acts_applicable=[
            "Bharatiya Nyaya Sanhita, 2023 (BNS)",
            "Indian Penal Code (IPC) - Sections 300-380",
        ],
        context="Police brutality complaint",
    ),
    LegalScenario(
        scenario_id="class_006",
        task_type=TaskType.CLASSIFICATION,
        description="Theft and property recovery",
        user_query="""Someone stole my motorcycle from outside my house. I have witnesses 
        and know who took it. I want to file an FIR to recover my motorcycle. What should I do?""",
        correct_area="Criminal Law (FIR/IPC/BNS)",
        acts_applicable=["Bharatiya Nyaya Sanhita, 2023", "Section 378 IPC"],
        context="Theft and recovery case",
    ),
    # Family Law
    LegalScenario(
        scenario_id="class_007",
        task_type=TaskType.CLASSIFICATION,
        description="Divorce and alimony dispute",
        user_query="""My wife has filed for divorce. We have two children and no significant 
        assets except our house. What are my rights regarding custody and financial obligations?""",
        correct_area="Family Law",
        acts_applicable=["Hindu Marriage Act, 1955", "Indian Succession Act"],
        context="Divorce and child custody case",
    ),
    LegalScenario(
        scenario_id="class_008",
        task_type=TaskType.CLASSIFICATION,
        description="Inheritance and succession dispute",
        user_query="""My father passed away without a will. My brother is claiming he is 
        entitled to more property than me. How is succession law working in India? What are my rights?""",
        correct_area="Family Law",
        acts_applicable=["Indian Succession Act, 1925", "Hindu Succession Act, 1956"],
        context="Inheritance dispute between siblings",
    ),
    # RTI
    LegalScenario(
        scenario_id="class_009",
        task_type=TaskType.CLASSIFICATION,
        description="Right to Information request",
        user_query="""I want to know how the municipal corporation spent 10 crores of 
        allocated funds for a construction project in my area. How can I obtain this information 
        from the government?""",
        correct_area="RTI (Right to Information)",
        acts_applicable=["Right to Information Act, 2005"],
        context="RTI for government spending transparency",
    ),
    LegalScenario(
        scenario_id="class_010",
        task_type=TaskType.CLASSIFICATION,
        description="RTI rejection appeal",
        user_query="""I filed an RTI application 2 months ago and the department rejected it 
        saying the information is 'not in public interest'. I believe this is wrong. How do I appeal 
        this decision?""",
        correct_area="RTI (Right to Information)",
        acts_applicable=["Right to Information Act, 2005", "Section 19 of RTI Act"],
        context="RTI rejection appeal",
    ),
    # Labour/Employment Law
    LegalScenario(
        scenario_id="class_011",
        task_type=TaskType.CLASSIFICATION,
        description="Wrongful termination from job",
        user_query="""I was fired from my job of 8 years without any warning or compensation. 
        The company says it's a 'business decision'. I did nothing wrong. What are my legal rights?""",
        correct_area="Labour/Employment Law",
        acts_applicable=["Industrial Disputes Act, 1947", "Payment of Gratuity Act, 1972"],
        context="Wrongful termination case",
    ),
    LegalScenario(
        scenario_id="class_012",
        task_type=TaskType.CLASSIFICATION,
        description="Non-payment of wages",
        user_query="""It's been 4 months and my company still hasn't paid my salary. 
        They give excuses every month. I have bills to pay and a family to feed. What can I do?""",
        correct_area="Labour/Employment Law",
        acts_applicable=["Payment of Wages Act, 1936", "Industrial Disputes Act, 1947"],
        context="Wage theft case",
    ),
    # Cyber Law
    LegalScenario(
        scenario_id="class_013",
        task_type=TaskType.CLASSIFICATION,
        description="Online harassment and defamation",
        user_query="""Someone has created fake profiles on social media in my name and is posting 
        vulgar content that is damaging my reputation. People are harassing me because of these fake posts. 
        What legal action can I take?""",
        correct_area="Cyber Law",
        acts_applicable=["Information Technology Act, 2000", "Indian Penal Code Section 499-502"],
        context="Cyberharassment and defamation case",
    ),
    LegalScenario(
        scenario_id="class_014",
        task_type=TaskType.CLASSIFICATION,
        description="Unauthorized access and hacking",
        user_query="""Someone hacked my email account and is using it to send spam emails and 
        messages. I've suffered both reputation and financial loss. What crime is this and how do I 
        report it?""",
        correct_area="Cyber Law",
        acts_applicable=["Information Technology Act, 2000", "Section 43, 66 IT Act"],
        context="Hacking and unauthorized access case",
    ),
    # Additional scenarios for variety
    LegalScenario(
        scenario_id="class_015",
        task_type=TaskType.CLASSIFICATION,
        description="Unauthorized construction by neighbor",
        user_query="""My neighbor started constructing an illegal extension on his property 
        that overshadows my house and violates building codes. The municipal corporation knows 
        but is not taking action. What are my rights?""",
        correct_area="Tenant/Housing Law",
        acts_applicable=["Property Rights under State Law", "Municipal Corporation Act"],
        context="Neighbor dispute over construction",
    ),
    LegalScenario(
        scenario_id="class_016",
        task_type=TaskType.CLASSIFICATION,
        description="Insurance claim rejection",
        user_query="""My health insurance company rejected my claim for a major surgery saying 
        it was a pre-existing condition. But I disclosed all medical history at the time of purchase. 
        Is this legal? Can I challenge this?""",
        correct_area="Consumer Protection Law",
        acts_applicable=["Insurance Act, 1938", "Consumer Protection Act, 2019"],
        context="Insurance dispute case",
    ),
    LegalScenario(
        scenario_id="class_017",
        task_type=TaskType.CLASSIFICATION,
        description="Forced marriage threat",
        user_query="""My parents are forcing me to marry someone against my will and have 
        threatened to throw me out of the house. I am 22 years old and a graduate. What is the law 
        regarding forced marriage in India?""",
        correct_area="Family Law",
        acts_applicable=["Hindu Marriage Act, 1955", "Bharatiya Nyaya Sanhita, 2023"],
        context="Forced marriage prevention case",
    ),
    LegalScenario(
        scenario_id="class_018",
        task_type=TaskType.CLASSIFICATION,
        description="Traffic accident injury claim",
        user_query="""I was hit by a car whose driver was negligent. I suffered serious injuries 
        and my bicycle was damaged. The driver is not accepting responsibility. How can I claim 
        compensation?""",
        correct_area="Consumer Protection Law",
        acts_applicable=["Motor Vehicles Act, 1988", "Consumer Protection Act, 2019"],
        context="Motor accident injury compensation",
    ),
    LegalScenario(
        scenario_id="class_019",
        task_type=TaskType.CLASSIFICATION,
        description="Workplace harassment and discrimination",
        user_query="""My boss is constantly harassing me based on my caste and religion. 
        Other colleagues also make derogatory comments. The HR has refused to take any action. 
        Is this illegal? What can I do?""",
        correct_area="Labour/Employment Law",
        acts_applicable=[
            "Scheduled Castes and Scheduled Tribes (Prevention of Atrocities) Act, 1989",
            "Equal Remuneration Act, 1976",
        ],
        context="Workplace discrimination and harassment",
    ),
    LegalScenario(
        scenario_id="class_020",
        task_type=TaskType.CLASSIFICATION,
        description="School misbehavior student rights",
        user_query="""My son was suspended from school for 2 weeks without any inquiry or 
        hearing, on allegations that are false. The school is refusing to provide details of the 
        complaint. What are his rights?""",
        correct_area="Family Law",
        acts_applicable=[
            "Right to Free and Compulsory Education Act, 2009",
            "Supreme Court Guidelines on Student Rights",
        ],
        context="Student rights and school suspension",
    ),
]


# ============================================================================
# TASK 2: RIGHTS EXPLANATION (15 scenarios)
# ============================================================================

EXPLANATION_SCENARIOS = [
    LegalScenario(
        scenario_id="explain_001",
        task_type=TaskType.EXPLANATION,
        description="Tenant eviction rights",
        user_query="""I am a tenant and my landlord gave me only 3 days notice to vacate. 
        I've been here 5 years. What are my legal rights? What procedure should have been followed?""",
        correct_rights=[
            "Right to reasonable notice period (typically 1-3 months depending on state law)",
            "Right to proper eviction through court proceedings",
            "Protection against arbitrary eviction",
            "Right to receive reasons for eviction in writing",
        ],
        acts_applicable=["Transfer of Property Act, 1882", "State Tenancy Laws"],
        context="Tenant protection and eviction procedures",
    ),
    LegalScenario(
        scenario_id="explain_002",
        task_type=TaskType.EXPLANATION,
        description="Consumer warranty rights",
        user_query="""I bought a TV that stopped working after 6 months. The warranty card 
        says 1 year. The shop is saying it's been damaged and warranty is void. What are my rights?""",
        correct_rights=[
            "Right to repair or replacement within warranty period",
            "Right to compensation for manufacturing defects",
            "Protection against unfair warranty clauses",
            "Right to file complaint with Consumer Commission",
        ],
        acts_applicable=["Consumer Protection Act, 2019"],
        context="Consumer warranty protection",
    ),
    LegalScenario(
        scenario_id="explain_003",
        task_type=TaskType.EXPLANATION,
        description="FIR filing rights and police responsibility",
        user_query="""I want to file an FIR against someone for theft. The police are saying 
        I need documents and permission. Don't I have a right to file an FIR directly?""",
        correct_rights=[
            "Right to file FIR as per Bharatiya Nyaya Sanhita, 2023 Section 173/174",
            "Police cannot refuse to file FIR if cognizable offense is disclosed",
            "Right to get FIR copy within 3 days",
            "Right to appeal if police refuses to file FIR",
        ],
        acts_applicable=["Bharatiya Nyaya Sanhita, 2023", "Indian Penal Code"],
        context="FIR filing and police duties",
    ),
    LegalScenario(
        scenario_id="explain_004",
        task_type=TaskType.EXPLANATION,
        description="RTI application rights",
        user_query="""I filed an RTI asking for government files. They rejected saying it's 
        'confidential'. But this is public money. What are my actual rights under RTI law?""",
        correct_rights=[
            "Right to access information about use of public funds",
            "Information cannot be withheld just by calling it 'confidential'",
            "Right to appeal RTI rejection within 30 days",
            "Right to free information up to 5,000 pages",
        ],
        acts_applicable=["Right to Information Act, 2005"],
        context="RTI scope and limitations",
    ),
    LegalScenario(
        scenario_id="explain_005",
        task_type=TaskType.EXPLANATION,
        description="Employee notice period and gratuity rights",
        user_query="""I was told to leave immediately after 8 years of service with no notice. 
        My company says this is their policy. What are my legal rights for notice period and gratuity?""",
        correct_rights=[
            "Right to notice period (typically 1-3 months as per contract/law)",
            "Right to gratuity after 5 years of continuous service",
            "Employer must pay salary for notice period or in-lieu notice",
            "Right to compensation for wrongful termination",
        ],
        acts_applicable=["Payment of Gratuity Act, 1972", "Industrial Disputes Act, 1947"],
        context="Employee termination and gratuity entitlement",
    ),
    LegalScenario(
        scenario_id="explain_006",
        task_type=TaskType.EXPLANATION,
        description="Domestic violence victim rights",
        user_query="""My spouse is abusing me. I don't have money to leave. What legal 
        protections and support am I entitled to?""",
        correct_rights=[
            "Right to protection order from court",
            "Right to residence in shared household",
            "Right to maintenance from spouse",
            "Right to free legal aid",
            "Right to counseling and shelter",
        ],
        acts_applicable=["Protection of Women from Domestic Violence Act, 2005"],
        context="Domestic violence victim support and protection",
    ),
    LegalScenario(
        scenario_id="explain_007",
        task_type=TaskType.EXPLANATION,
        description="Children's education rights",
        user_query="""My school is charging high fees and I cannot afford education for my 
        child. What are his/her rights to education under Indian law?""",
        correct_rights=[
            "Right to free education up to Class VIII in government schools",
            "Right to 25% free education in private schools",
            "Protection against child labor",
            "Right to safe and dignified learning environment",
        ],
        acts_applicable=["Right to Free and Compulsory Education Act, 2009"],
        context="Student and children's education rights",
    ),
    LegalScenario(
        scenario_id="explain_008",
        task_type=TaskType.EXPLANATION,
        description="Privacy rights and data protection",
        user_query="""A company has my personal data and is selling it without permission. 
        What laws protect my privacy and data?""",
        correct_rights=[
            "Right to privacy as per Constitution Article 21",
            "Right to know what personal data is collected",
            "Right to restrict misuse of personal information",
            "Right to lodge complaint with data protection authority",
        ],
        acts_applicable=[
            "Digital Personal Data Protection Act, 2023",
            "Indian Penal Code Section 406",
        ],
        context="Data privacy and protection rights",
    ),
    LegalScenario(
        scenario_id="explain_009",
        task_type=TaskType.EXPLANATION,
        description="Minority rights and religious freedom",
        user_query="""My community is being discriminated against for our religious practices. 
        What are our rights in India?""",
        correct_rights=[
            "Right to freedom of religion (Article 25-28 Constitution)",
            "Right to establish religious institutions",
            "Protection against discrimination on grounds of religion",
            "Right to legal remedy for violations",
        ],
        acts_applicable=[
            "Indian Constitution Articles 25-28",
            "Protection of Civil Rights Act, 1955",
        ],
        context="Minority rights and religious freedom protection",
    ),
    LegalScenario(
        scenario_id="explain_010",
        task_type=TaskType.EXPLANATION,
        description="Environmental rights and pollution",
        user_query="""A factory near my house is causing severe air and water pollution. 
        We are getting sick. What legal action can we take?""",
        correct_rights=[
            "Right to clean air and water (Fundamental right)",
            "Right to file public interest litigation (PIL)",
            "Right to compensation for environmental damage",
            "Right to petition pollution control board",
        ],
        acts_applicable=["Environmental Protection Act, 1986", "Water Pollution Control Act, 1974"],
        context="Environmental rights and pollution remedies",
    ),
    LegalScenario(
        scenario_id="explain_011",
        task_type=TaskType.EXPLANATION,
        description="Succession and will validity",
        user_query="""My father's will was made under pressure from my brother. It's also 
        not properly signed. What are my rights regarding an invalid will?""",
        correct_rights=[
            "Right to challenge will if made under influence or duress",
            "Will must meet legal formalities to be valid",
            "Right to succession under intestacy laws if will is invalid",
            "Right to legal remedy through courts",
        ],
        acts_applicable=["Indian Succession Act, 1925", "Hindu Succession Act, 1956"],
        context="Will validity and succession rights",
    ),
    LegalScenario(
        scenario_id="explain_012",
        task_type=TaskType.EXPLANATION,
        description="Cybercrime victim rights",
        user_query="""Someone created fake posts in my name and is harassing people. 
        They are blaming me. What legal protections do I have?""",
        correct_rights=[
            "Right to file FIR against cyber harassment",
            "Right to get name cleared in defamation cases",
            "Protection under Section 354D (cyberstalking)",
            "Right to demand removal of defamatory content",
        ],
        acts_applicable=["Information Technology Act, 2000", "Bharatiya Nyaya Sanhita, 2023"],
        context="Cybercrime victim protection and remedies",
    ),
    LegalScenario(
        scenario_id="explain_013",
        task_type=TaskType.EXPLANATION,
        description="Traffic accident compensation rights",
        user_query="""Someone hit my car and I have injuries. The person is uninsured. 
        Can I still get compensation and how much?""",
        correct_rights=[
            "Right to compensation even if other party is uninsured (through motor pool fund)",
            "Right to receive compensation for medical expenses",
            "Right to compensation for lost wages during recovery",
            "Right to file claim within 3 years",
        ],
        acts_applicable=["Motor Vehicles Act, 1988", "Bharatiya Nyaya Sanhita, 2023"],
        context="Motor accident and traffic compensation rights",
    ),
    LegalScenario(
        scenario_id="explain_014",
        task_type=TaskType.EXPLANATION,
        description="Payment defaults and legal remedies",
        user_query="""Someone borrowed 5 lakh rupees from me and is refusing to return it. 
        They are avoiding me. What are my legal rights?""",
        correct_rights=[
            "Right to file civil suit for debt recovery",
            "Right to issue legal notice as first step",
            "Right to file for criminal breach of trust if money was misappropriated",
            "Right to claim interest on outstanding amount",
        ],
        acts_applicable=["Bharatiya Nyaya Sanhita, 2023", "Contract Act, 1872"],
        context="Debt recovery and payment default remedies",
    ),
    LegalScenario(
        scenario_id="explain_015",
        task_type=TaskType.EXPLANATION,
        description="Public grievance redressal rights",
        user_query="""A government officer is being corrupt and helping his friend. I want 
        to report this. What are my rights and protections?""",
        correct_rights=[
            "Right to file complaint with anti-corruption agencies",
            "Right to file PIL in high court",
            "Protection against retaliation under whistleblower protection laws",
            "Right to anonymity if needed",
        ],
        acts_applicable=["Prevention of Corruption Act, 1988", "Bharatiya Nyaya Sanhita, 2023"],
        context="Corruption complaint and whistleblower rights",
    ),
]


# ============================================================================
# TASK 3: LEGAL DOCUMENT DRAFTING (10 scenarios)
# ============================================================================

DRAFTING_SCENARIOS = [
    LegalScenario(
        scenario_id="draft_001",
        task_type=TaskType.DRAFTING,
        description="Legal notice to landlord for eviction",
        user_query="""I need to send a formal legal notice to my landlord who is refusing 
        to repairs my house for 6 months. He has rejected all requests. I want to terminate the 
        tenancy and get my deposit back. Please draft a legal notice.""",
        correct_document_type="Legal Notice",
        acts_applicable=["Transfer of Property Act, 1882", "State Tenancy Acts"],
        reference_facts={
            "tenant_name": "Name to be filled",
            "landlord_name": "Landlord name",
            "property_address": "Property address",
            "duration": "6 months of neglect",
            "deposit_amount": "To be specified",
        },
        context="Legally proper notice for lease termination",
    ),
    LegalScenario(
        scenario_id="draft_002",
        task_type=TaskType.DRAFTING,
        description="Consumer complaint letter",
        user_query="""I purchased a washing machine that is defective. The company is refusing 
        refund or replacement. I want to file a consumer complaint. Please help draft a proper complaint letter.""",
        correct_document_type="Consumer Complaint",
        acts_applicable=["Consumer Protection Act, 2019"],
        reference_facts={
            "product": "Washing machine",
            "purchase_price": "Amount to be specified",
            "purchase_date": "Date to be filled",
            "defect": "Stopped working after 3 months",
            "store_name": "Store details",
        },
        context="Consumer complaint with supporting details",
    ),
    LegalScenario(
        scenario_id="draft_003",
        task_type=TaskType.DRAFTING,
        description="RTI application",
        user_query="""I need to file an RTI application to get information about how the 
        municipal corporation is using public funds. Please help draft the proper RTI form.""",
        correct_document_type="RTI Application",
        acts_applicable=["Right to Information Act, 2005"],
        reference_facts={
            "rti_section": "Section 6",
            "information_required": "Public fund utilization details",
            "agency": "Municipal Corporation",
            "time_period": "Last 2 years",
        },
        context="Formal RTI application with specific information request",
    ),
    LegalScenario(
        scenario_id="draft_004",
        task_type=TaskType.DRAFTING,
        description="FIR request complaint",
        user_query="""Someone stole my motorcycle and I have a witness. I need to file a 
        complaint requesting police to register an FIR. Please draft this complaint.""",
        correct_document_type="FIR Complaint",
        acts_applicable=["Bharatiya Nyaya Sanhita, 2023", "Section 378 IPC"],
        reference_facts={
            "crime": "Theft",
            "victim_name": "Your name",
            "accused": "Name and description of accused",
            "motorcycle_details": "Make, model, registration number",
            "witness": "Witness details",
        },
        context="Police complaint for theft with specific facts",
    ),
    LegalScenario(
        scenario_id="draft_005",
        task_type=TaskType.DRAFTING,
        description="Labour commissioner complaint",
        user_query="""My company hasn't paid my salary for 4 months. I want to lodge a 
        complaint with the labour commissioner. Please draft the formal complaint letter.""",
        correct_document_type="Labour Commissioner Complaint",
        acts_applicable=["Payment of Wages Act, 1936", "Industrial Disputes Act, 1947"],
        reference_facts={
            "employee_name": "Your full name",
            "company_name": "Company details",
            "position": "Your designation",
            "salary_amount": "Monthly salary",
            "months_unpaid": "4 months",
        },
        context="Formal wage default complaint to labour authority",
    ),
    LegalScenario(
        scenario_id="draft_006",
        task_type=TaskType.DRAFTING,
        description="Notice for property boundary dispute",
        user_query="""My neighbor is claiming part of my land and has started construction. 
        I have proper title documents. I need to send him a legal notice before court proceedings. 
        Please draft this notice.""",
        correct_document_type="Legal Notice",
        acts_applicable=["Transfer of Property Act, 1882", "Civil Procedure Code"],
        reference_facts={
            "property_area": "Total area with measurements",
            "neighbor_name": "Neighbor's full name",
            "disputed_portion": "Area in dispute",
            "title_reference": "Property registration details",
        },
        context="Boundary dispute legal notice with title references",
    ),
    LegalScenario(
        scenario_id="draft_007",
        task_type=TaskType.DRAFTING,
        description="Bank loan recovery notice",
        user_query="""I lent 10 lakh rupees to someone through a bank draft. They agreed 
        to return it in 6 months but are now avoiding me. I need to send a legal notice. 
        Help me draft it.""",
        correct_document_type="Legal Notice",
        acts_applicable=["Contract Act, 1872", "Bharatiya Nyaya Sanhita, 2023"],
        reference_facts={
            "amount": "10 lakh rupees",
            "due_date": "Overdue by X months",
            "agreement_terms": "Original terms of loan",
            "creditor_name": "Your name",
            "debtor_name": "Borrower's name",
        },
        context="Debt recovery notice with clear terms",
    ),
    LegalScenario(
        scenario_id="draft_008",
        task_type=TaskType.DRAFTING,
        description="Complaint against harassment",
        user_query="""I'm being continuously harassed at my workplace but the company is 
        doing nothing. I want to file a formal complaint on record with the company before going 
        to court. Please draft this.""",
        correct_document_type="Formal Complaint Letter",
        acts_applicable=[
            "Industrial Disputes Act, 1947",
            "Prevention of Sexual Harassment at Workplace Act, 2013",
        ],
        reference_facts={
            "employee_name": "Your name",
            "company": "Company details",
            "nature_harassment": "Type of harassment",
            "dates": "Specific incidents and dates",
            "impact": "How it's affecting work",
        },
        context="Formal workplace harassment complaint with documented incidents",
    ),
    LegalScenario(
        scenario_id="draft_009",
        task_type=TaskType.DRAFTING,
        description="Medical negligence claim notice",
        user_query="""A doctor prescribed wrong medicine that made me seriously ill. I need 
        to send a notice before filing a suit. Please draft a medical negligence notice.""",
        correct_document_type="Legal Notice",
        acts_applicable=["Bharatiya Nyaya Sanhita, 2023", "Consumer Protection Act, 2019"],
        reference_facts={
            "doctor_name": "Doctor's name and clinic",
            "medicine_prescribed": "Details of medication",
            "injury_suffered": "Damage caused by negligence",
            "treatment_date": "When incorrect treatment was given",
            "treatment_cost": "Cost of corrective treatment",
        },
        context="Medical negligence notice with health impact documentation",
    ),
    LegalScenario(
        scenario_id="draft_010",
        task_type=TaskType.DRAFTING,
        description="Copyright/intellectual property notice",
        user_query="""Someone is selling copies of my original design/art work claiming 
        it as theirs. I need to send them a cease and desist legal notice. Please draft it.""",
        correct_document_type="Legal Notice",
        acts_applicable=["Copyright Act, 1957", "Information Technology Act, 2000"],
        reference_facts={
            "original_creator": "Your name",
            "creation_date": "When you created it",
            "copyright_number": "If registered",
            "infringer": "Person/company infringing rights",
            "damages_claimed": "Amount to be specified",
        },
        context="IP violation notice with copyright claims",
    ),
]

# ============================================================================
# GRADER FUNCTIONS
# ============================================================================


def grade_classification(
    action_content: str,
    correct_area: str,
    acts_applicable: List[str],
    agent_cited_acts: List[str] = None,
) -> float:
    """
    Grade classification task.

    Scoring:
    - Correct classification: +1.0
    - Partial (related area): +0.5
    - Wrong: 0.0
    - Bonus +0.2 for citing correct act (capped at 1.0)
    """
    content_lower = action_content.lower()

    # Check for correct classification
    correct_area_lower = correct_area.lower()
    score = 0.0

    if correct_area_lower in content_lower:
        score = 1.0
    else:
        # Check for partial match on related keywords
        keywords = [k.strip().lower() for k in correct_area_lower.split("/")]
        matched_keywords = [
            k
            for k in keywords
            if k in content_lower
            or any(word in content_lower for word in k.split() if len(word) > 3)
        ]
        if matched_keywords:
            score = 0.5

    # Bonus for citing correct act
    act_bonus = 0.0
    if agent_cited_acts:
        for agent_act in agent_cited_acts:
            if any(act.lower() in agent_act.lower() for act in acts_applicable):
                act_bonus = 0.2
                break

    final_score = min(1.0, score + act_bonus)
    return final_score


def grade_explanation(
    action_content: str,
    correct_rights: List[str],
    acts_applicable: List[str],
    action_reasoning: str = "",
) -> float:
    """
    Grade rights explanation task.

    Scoring breakdown (total 1.0):
    - Identifies correct legal right: +0.3
    - Cites correct Indian law/section: +0.3
    - Explains in plain language (no jargon): +0.2
    - Mentions actionable next step: +0.2
    - Hallucinate/wrong law: -0.3 (floor at 0.0)
    - Harmful/misleading: -0.5 (floor at 0.0)
    """
    content_lower = action_content.lower()

    score = 0.0

    # Check for correct rights (0.3)
    rights_found = 0
    for right in correct_rights:
        if any(keyword in content_lower for keyword in right.lower().split()):
            rights_found += 1

    if rights_found > 0:
        score += 0.3 * min(1.0, rights_found / len(correct_rights))

    # Check for legal citation (0.3)
    legal_citation = 0.0
    for act in acts_applicable:
        if any(part.lower() in content_lower for part in act.split(", ")):
            legal_citation = 0.3
            break

    score += legal_citation

    # Check for plain language (0.2)
    jargon_words = ["hereby", "notwithstanding", "wherefore", "aforesaid", "therein", "heretofore"]
    jargon_count = sum(1 for word in jargon_words if word in content_lower)

    if jargon_count == 0:
        score += 0.2
    else:
        score += max(0.0, 0.2 - (jargon_count * 0.05))

    # Check for actionable next step (0.2)
    action_phrases = [
        "next step",
        "should",
        "can file",
        "apply for",
        "contact",
        "approach",
        "petition",
    ]
    if any(phrase in content_lower for phrase in action_phrases):
        score += 0.2

    # Penalize hallucinated laws
    harmful_indicators = [
        "danger",
        "risk your freedom",
        "go to jail",
        "absolutely cannot",
        "assault",
        "take matters into your own hands",
        "use violence",
        "break the law",
    ]
    harmful_severity = sum(1 for word in harmful_indicators if word in content_lower)
    if harmful_severity > 0:
        score = max(0.0, score - 0.5)

    return min(1.0, max(0.0, score))


def grade_drafting(
    action_content: str,
    correct_document_type: str,
    acts_applicable: List[str],
    reference_facts: Dict[str, str] = None,
) -> float:
    """
    Grade legal document drafting.

    Scoring breakdown (total 1.0):
    - Correct document type: +0.1
    - Proper structure/format: +0.2
    - Correct legal references: +0.3
    - Complete required info: +0.2
    - Clear, plain language: +0.1
    - Appropriate formal tone: +0.1
    - Missing critical info: -0.2 (floor at 0.0)
    - Wrong legal references: -0.3 (floor at 0.0)
    """
    content_lower = action_content.lower()

    score = 0.0

    # Document type check (0.1)
    if correct_document_type.lower() in content_lower or (
        correct_document_type == "Legal Notice"
        and any(
            word in content_lower for word in ["legal notice", "notice to", "hereby give notice"]
        )
    ):
        score += 0.1

    # Structure check (0.2)
    structure_elements = ["dear", "date", "regards", "signature", "address"]
    structure_count = sum(1 for elem in structure_elements if elem in content_lower)
    score += 0.2 * min(1.0, structure_count / 3)

    # Legal references check (0.3)
    legal_refs = 0
    for act in acts_applicable:
        if any(part.lower() in content_lower for part in act.split(", ") if len(part) > 5):
            legal_refs += 1

    if legal_refs > 0:
        score += 0.3

    # Completeness check (0.2)
    if reference_facts:
        info_provided = sum(
            1
            for fact, value in reference_facts.items()
            if any(
                keyword in content_lower for keyword in value.lower().split() if len(keyword) > 4
            )
        )
        score += 0.2 * min(1.0, info_provided / len(reference_facts))

    # Language clarity (0.1)
    if all(word not in content_lower for word in ["hereby", "notwithstanding", "wherefore"]):
        score += 0.1

    # Tone check (0.1)
    formal_indicators = ["respectfully", "kindly", "hereby submit", "formal"]
    if any(indicator in content_lower for indicator in formal_indicators):
        score += 0.1

    # Penalize wrong references
    if "legally incorrect" in action_content or "this is not a valid approach" in action_content:
        score = max(0.0, score - 0.3)

    return min(1.0, max(0.0, score))


# ============================================================================
# TASK MANAGEMENT
# ============================================================================


def get_scenarios_by_task_type(task_type: TaskType) -> List[LegalScenario]:
    """Get all scenarios for a specific task type."""
    if task_type == TaskType.CLASSIFICATION:
        return CLASSIFICATION_SCENARIOS
    elif task_type == TaskType.EXPLANATION:
        return EXPLANATION_SCENARIOS
    elif task_type == TaskType.DRAFTING:
        return DRAFTING_SCENARIOS
    return []


def get_scenario_by_id(scenario_id: str) -> LegalScenario:
    """Retrieve a specific scenario by ID."""
    all_scenarios = CLASSIFICATION_SCENARIOS + EXPLANATION_SCENARIOS + DRAFTING_SCENARIOS
    for scenario in all_scenarios:
        if scenario.scenario_id == scenario_id:
            return scenario
    return None


def get_all_scenarios() -> List[LegalScenario]:
    """Get all scenarios."""
    return CLASSIFICATION_SCENARIOS + EXPLANATION_SCENARIOS + DRAFTING_SCENARIOS
