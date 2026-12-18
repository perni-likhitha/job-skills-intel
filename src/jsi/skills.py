
import re

# Expanded Skill Taxonomy
SKILL_TAXONOMY = {
    # Programming Languages
    "Python": ["python"],
    "Java": ["java"],
    "JavaScript": ["javascript"],
    "TypeScript": ["typescript"],
    "C": ["c programming", "c language"],
    "C++": ["c++"],
    "C#": ["c#"],
    "R": ["r programming", "r language"],
    "Go": ["golang"],
    "Ruby": ["ruby"],
    "PHP": ["php"],
    "Swift": ["swift programming"],
    "Kotlin": ["kotlin"],
    "Scala": ["scala"],
    "Perl": ["perl"],
    "Rust": ["rust programming"],
    "MATLAB": ["matlab"],
    "Dart": ["dart programming"],
    "Shell Scripting": ["shell scripting"],
    "Bash": ["bash"],

    # Data Analysis and BI
    "SQL": ["sql", "structured query language"],
    "Excel": ["excel", "microsoft excel"],
    "Power BI": ["power bi"],
    "Tableau": ["tableau"],
    "Looker": ["looker"],
    "QlikView": ["qlikview"],
    "Qlik Sense": ["qlik sense"],
    "Google Sheets": ["google sheets"],
    "Google Analytics": ["google analytics"],
    "Data Analysis": ["data analysis", "data analytics"],
    "Data Visualization": ["data visualization"],
    "Business Intelligence": ["business intelligence"],
    "Statistical Analysis": ["statistical analysis"],
    "Reporting": ["reporting"],
    "Dashboard Development": ["dashboard development"],
    "Advanced Excel": ["advanced excel"],
    "Pivot Tables": ["pivot tables"],
    "VLOOKUP": ["vlookup"],
    "Power Query": ["power query"],
    "DAX": ["dax"],

    # Data Science and Machine Learning
    "Machine Learning": ["machine learning"],
    "Deep Learning": ["deep learning"],
    "Artificial Intelligence": ["artificial intelligence"],
    "Natural Language Processing": ["natural language processing", "nlp"],
    "Computer Vision": ["computer vision"],
    "Predictive Modeling": ["predictive modeling"],
    "Data Mining": ["data mining"],
    "Data Science": ["data science"],
    "Big Data": ["big data"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "SciPy": ["scipy"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "Keras": ["keras"],
    "OpenCV": ["opencv"],
    "NLTK": ["nltk"],
    "SpaCy": ["spacy"],
    "Hugging Face": ["hugging face"],
    "Generative AI": ["generative ai"],
    "Large Language Models": ["large language models"],
    "Prompt Engineering": ["prompt engineering"],
    "Time Series Analysis": ["time series analysis"],
    "A/B Testing": ["a/b testing"],
    "Hypothesis Testing": ["hypothesis testing"],
    "Regression Analysis": ["regression analysis"],
    "Deep Neural Networks": ["deep neural networks"],
    "Reinforcement Learning": ["reinforcement learning"],
    "Feature Engineering": ["feature engineering"],

    # Cloud Computing
    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure", "microsoft azure"],
    "Google Cloud": ["google cloud"],
    "Cloud Computing": ["cloud computing"],
    "AWS Lambda": ["aws lambda"],
    "Amazon S3": ["amazon s3"],
    "EC2": ["ec2"],
    "Azure DevOps": ["azure devops"],
    "Google BigQuery": ["bigquery", "google bigquery"],
    "Snowflake": ["snowflake"],
    "Databricks": ["databricks"],

    # Databases and Data Engineering
    "MySQL": ["mysql"],
    "PostgreSQL": ["postgresql"],
    "MongoDB": ["mongodb"],
    "Oracle Database": ["oracle database"],
    "SQL Server": ["sql server"],
    "Redis": ["redis"],
    "Cassandra": ["cassandra"],
    "DynamoDB": ["dynamodb"],
    "SQLite": ["sqlite"],
    "Elasticsearch": ["elasticsearch"],
    "Apache Spark": ["apache spark", "pyspark"],
    "Apache Kafka": ["apache kafka", "kafka"],
    "Hadoop": ["hadoop"],
    "ETL": ["etl"],
    "Data Warehousing": ["data warehousing"],
    "Data Pipelines": ["data pipelines"],
    "Airflow": ["airflow", "apache airflow"],
    "dbt": ["dbt"],

    # Web Development
    "HTML": ["html"],
    "CSS": ["css"],
    "React": ["react"],
    "Angular": ["angular"],
    "Vue.js": ["vue.js", "vuejs"],
    "Node.js": ["node.js", "nodejs"],
    "Express.js": ["express.js"],
    "Django": ["django"],
    "Flask": ["flask"],
    "FastAPI": ["fastapi"],
    "Spring Boot": ["spring boot"],
    "ASP.NET": ["asp.net"],
    "REST API": ["rest api"],
    "GraphQL": ["graphql"],
    "Bootstrap": ["bootstrap"],
    "jQuery": ["jquery"],
    "Next.js": ["next.js", "nextjs"],
    "WordPress": ["wordpress"],

    # DevOps and Software Tools
    "Git": ["git"],
    "GitHub": ["github"],
    "GitLab": ["gitlab"],
    "Docker": ["docker"],
    "Kubernetes": ["kubernetes"],
    "Jenkins": ["jenkins"],
    "Terraform": ["terraform"],
    "Ansible": ["ansible"],
    "Linux": ["linux"],
    "Unix": ["unix"],
    "CI/CD": ["ci/cd"],
    "Maven": ["maven"],
    "Gradle": ["gradle"],
    "Jira": ["jira"],
    "Confluence": ["confluence"],
    "Postman": ["postman"],
    "Selenium": ["selenium"],
    "JUnit": ["junit"],
    "Pytest": ["pytest"],

    # Cybersecurity and Networking
    "Cybersecurity": ["cybersecurity"],
    "Information Security": ["information security"],
    "Network Security": ["network security"],
    "Penetration Testing": ["penetration testing"],
    "Ethical Hacking": ["ethical hacking"],
    "Firewall Management": ["firewall management"],
    "Networking": ["computer networking"],
    "TCP/IP": ["tcp/ip"],
    "VPN": ["vpn"],
    "Cryptography": ["cryptography"],

    # Business and Management
    "Communication": ["communication skills", "verbal communication"],
    "Leadership": ["leadership"],
    "Project Management": ["project management"],
    "Agile": ["agile methodology"],
    "Scrum": ["scrum"],
    "Business Analysis": ["business analysis"],
    "Problem Solving": ["problem solving"],
    "Critical Thinking": ["critical thinking"],
    "Teamwork": ["teamwork", "team collaboration"],
    "Time Management": ["time management"],
    "Stakeholder Management": ["stakeholder management"],
    "Strategic Planning": ["strategic planning"],
    "Risk Management": ["risk management"],
    "Requirements Gathering": ["requirements gathering"],
    "Process Improvement": ["process improvement"],
    "Financial Analysis": ["financial analysis"],
    "Budgeting": ["budgeting"],
    "Customer Service": ["customer service"],
    "Sales": ["sales experience"],
    "Marketing": ["marketing"],
    "Digital Marketing": ["digital marketing"],
    "SEO": ["search engine optimization"],
    "Content Writing": ["content writing"],
    "Recruitment": ["recruitment"],
    "Talent Acquisition": ["talent acquisition"],
    "Human Resources": ["human resources"],
    "Supply Chain Management": ["supply chain management"],
    "Operations Management": ["operations management"],
    "Presentation Skills": ["presentation skills"],
    "Negotiation": ["negotiation skills"],
    "Adaptability": ["adaptability"],
    "Attention to Detail": ["attention to detail"],
}


def extract_skills(text):
    """
    Extract skills from a job description.
    Returns a list of identified skills.
    """

    if not isinstance(text, str):
        return []

    text = text.lower()
    extracted_skills = []

    for skill, keywords in SKILL_TAXONOMY.items():
        for keyword in keywords:
            pattern = (
                r"(?<![a-z0-9+#.])"
                + re.escape(keyword.lower())
                + r"(?![a-z0-9+#.])"
            )

            if re.search(pattern, text):
                extracted_skills.append(skill)
                break

    return extracted_skills
