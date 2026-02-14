"""
Curated job role requirements database
Based on real job market data (2024-2025)
"""

ROLE_DATABASE = {
    "AI Engineer": {
        "required_technical": [
            "Python",
            "PyTorch or TensorFlow",
            "Machine Learning Algorithms",
            "REST APIs",
            "Git/GitHub",
            "Data Preprocessing",
            "Model Deployment"
        ],
        "required_soft": [
            "Problem Solving",
            "Communication",
            "Collaboration",
            "Analytical Thinking"
        ],
        "nice_to_have": [
            "LLM Fine-tuning",
            "Vector Databases (Pinecone, Weaviate)",
            "Docker & Kubernetes",
            "AWS/GCP/Azure",
            "MLOps Tools",
            "Hugging Face Transformers"
        ],
        "avg_salary": "$120,000 - $180,000",
        "market_demand": "Very High",
        "growth_trend": "Rapidly Growing",
        "typical_responsibilities": [
            "Design and implement ML models",
            "Deploy AI systems to production",
            "Optimize model performance",
            "Collaborate with cross-functional teams"
        ]
    },
    
    "Full Stack Developer": {
        "required_technical": [
            "JavaScript/TypeScript",
            "React or Vue.js",
            "Node.js or Python (Backend)",
            "SQL Databases (PostgreSQL, MySQL)",
            "Git/GitHub",
            "RESTful APIs",
            "HTML/CSS"
        ],
        "required_soft": [
            "Agile Methodologies",
            "Code Review Skills",
            "Documentation",
            "Time Management"
        ],
        "nice_to_have": [
            "Docker",
            "CI/CD Pipelines",
            "AWS or Azure",
            "GraphQL",
            "Redis/Caching",
            "Microservices Architecture"
        ],
        "avg_salary": "$90,000 - $140,000",
        "market_demand": "High",
        "growth_trend": "Steady Growth",
        "typical_responsibilities": [
            "Build full-stack web applications",
            "Design database schemas",
            "Write clean, maintainable code",
            "Deploy and maintain applications"
        ]
    },
    
    "Data Scientist": {
        "required_technical": [
            "Python",
            "Pandas & NumPy",
            "Statistical Analysis",
            "SQL",
            "Data Visualization (Matplotlib, Seaborn)",
            "Machine Learning (Scikit-learn)",
            "Jupyter Notebooks"
        ],
        "required_soft": [
            "Critical Thinking",
            "Storytelling with Data",
            "Business Acumen",
            "Communication"
        ],
        "nice_to_have": [
            "Deep Learning (PyTorch/TensorFlow)",
            "Big Data Tools (Spark, Hadoop)",
            "Cloud Platforms (AWS, GCP)",
            "A/B Testing",
            "Tableau or Power BI",
            "R Programming"
        ],
        "avg_salary": "$100,000 - $160,000",
        "market_demand": "High",
        "growth_trend": "Growing",
        "typical_responsibilities": [
            "Analyze complex datasets",
            "Build predictive models",
            "Communicate insights to stakeholders",
            "Design experiments and A/B tests"
        ]
    },
    
    "DevOps Engineer": {
        "required_technical": [
            "Linux/Unix Systems",
            "Docker & Kubernetes",
            "CI/CD Tools (Jenkins, GitLab CI)",
            "Cloud Platforms (AWS/GCP/Azure)",
            "Infrastructure as Code (Terraform, Ansible)",
            "Git",
            "Scripting (Bash, Python)"
        ],
        "required_soft": [
            "Problem Solving",
            "Collaboration",
            "Process Improvement",
            "Incident Management"
        ],
        "nice_to_have": [
            "Monitoring Tools (Prometheus, Grafana)",
            "Service Mesh (Istio)",
            "Security Best Practices",
            "Database Administration",
            "Networking Fundamentals"
        ],
        "avg_salary": "$110,000 - $165,000",
        "market_demand": "Very High",
        "growth_trend": "Rapidly Growing",
        "typical_responsibilities": [
            "Automate deployment pipelines",
            "Manage cloud infrastructure",
            "Monitor system performance",
            "Ensure high availability"
        ]
    },
    
    "Mobile Developer (iOS/Android)": {
        "required_technical": [
            "Swift (iOS) or Kotlin (Android)",
            "Mobile UI/UX Patterns",
            "RESTful API Integration",
            "Git/GitHub",
            "Xcode or Android Studio",
            "Data Persistence (Core Data, Room)"
        ],
        "required_soft": [
            "Attention to Detail",
            "User-Centric Thinking",
            "Debugging Skills",
            "Collaboration"
        ],
        "nice_to_have": [
            "React Native or Flutter",
            "Firebase",
            "Push Notifications",
            "App Store Optimization",
            "Unit Testing",
            "CI/CD for Mobile"
        ],
        "avg_salary": "$95,000 - $150,000",
        "market_demand": "High",
        "growth_trend": "Steady",
        "typical_responsibilities": [
            "Build native mobile applications",
            "Optimize app performance",
            "Implement new features",
            "Submit apps to stores"
        ]
    },
    
    "Backend Developer": {
        "required_technical": [
            "Python/Java/Node.js",
            "RESTful API Design",
            "SQL Databases (PostgreSQL, MySQL)",
            "Authentication & Authorization",
            "Git/GitHub",
            "Server Management"
        ],
        "required_soft": [
            "System Design Thinking",
            "Problem Solving",
            "Code Quality Focus",
            "Documentation"
        ],
        "nice_to_have": [
            "GraphQL",
            "Message Queues (RabbitMQ, Kafka)",
            "NoSQL Databases (MongoDB, Redis)",
            "Microservices",
            "Docker",
            "Cloud Platforms"
        ],
        "avg_salary": "$95,000 - $145,000",
        "market_demand": "High",
        "growth_trend": "Steady Growth",
        "typical_responsibilities": [
            "Design and build APIs",
            "Optimize database queries",
            "Ensure system scalability",
            "Write clean, tested code"
        ]
    },
    
    "Frontend Developer": {
        "required_technical": [
            "JavaScript/TypeScript",
            "React or Vue.js or Angular",
            "HTML5 & CSS3",
            "Responsive Design",
            "Git/GitHub",
            "RESTful API Consumption",
            "Web Performance Optimization"
        ],
        "required_soft": [
            "Design Sensitivity",
            "Attention to Detail",
            "User Experience Focus",
            "Collaboration with Designers"
        ],
        "nice_to_have": [
            "Next.js or Nuxt.js",
            "State Management (Redux, Zustand)",
            "Testing (Jest, Cypress)",
            "Accessibility (WCAG)",
            "Build Tools (Webpack, Vite)",
            "CSS Preprocessors (Sass)"
        ],
        "avg_salary": "$85,000 - $130,000",
        "market_demand": "High",
        "growth_trend": "Steady",
        "typical_responsibilities": [
            "Build responsive web interfaces",
            "Implement designs pixel-perfect",
            "Optimize frontend performance",
            "Ensure cross-browser compatibility"
        ]
    },
    
    "Software Engineer": {
        "required_technical": [
            "Proficiency in 1-2 languages (Python/Java/C++/JavaScript)",
            "Data Structures & Algorithms",
            "Object-Oriented Programming",
            "Git/Version Control",
            "Debugging & Testing",
            "SQL Basics"
        ],
        "required_soft": [
            "Problem Solving",
            "Communication",
            "Teamwork",
            "Adaptability"
        ],
        "nice_to_have": [
            "System Design Knowledge",
            "Cloud Platforms",
            "CI/CD",
            "Agile/Scrum",
            "Design Patterns",
            "Code Review Experience"
        ],
        "avg_salary": "$90,000 - $150,000",
        "market_demand": "Very High",
        "growth_trend": "Steady Growth",
        "typical_responsibilities": [
            "Write clean, efficient code",
            "Participate in code reviews",
            "Debug and fix issues",
            "Collaborate on feature development"
        ]
    }
}


def get_all_roles():
    """Return list of all available roles"""
    return list(ROLE_DATABASE.keys())


def get_role_by_category(category):
    """
    Get roles by category (e.g., 'AI', 'Web', 'Mobile')
    """
    categories = {
        "AI/ML": ["AI Engineer", "Data Scientist"],
        "Web Development": ["Full Stack Developer", "Backend Developer", "Frontend Developer"],
        "Mobile": ["Mobile Developer (iOS/Android)"],
        "Infrastructure": ["DevOps Engineer"],
        "General": ["Software Engineer"]
    }
    
    return categories.get(category, [])