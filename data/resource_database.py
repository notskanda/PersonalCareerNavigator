"""
Curated learning resources database
Real, high-quality resources for each skill
"""

RESOURCE_DATABASE = {
    # Programming Languages
    "Python": {
        "courses": [
            "freeCodeCamp - Python for Beginners (YouTube)",
            "Corey Schafer - Python Tutorials Playlist",
            "CS50P - Harvard's Introduction to Python",
            "Python Official Tutorial"
        ],
        "projects": [
            "Build a CLI Todo App",
            "Create a Web Scraper with BeautifulSoup",
            "Make a REST API with Flask",
            "Automate File Organization Script"
        ],
        "docs": "https://docs.python.org/3/",
        "practice": [
            "LeetCode Python Track",
            "HackerRank Python Domain",
            "Exercism Python Track"
        ]
    },
    
    "JavaScript": {
        "courses": [
            "freeCodeCamp - JavaScript Algorithms and Data Structures",
            "JavaScript.info - Modern JavaScript Tutorial",
            "Wes Bos - JavaScript30",
            "MDN JavaScript Guide"
        ],
        "projects": [
            "Build a Calculator App",
            "Create a Todo List with LocalStorage",
            "Make a Weather App with API",
            "Build a Chrome Extension"
        ],
        "docs": "https://developer.mozilla.org/en-US/docs/Web/JavaScript",
        "practice": [
            "CodeWars JavaScript Challenges",
            "LeetCode JavaScript Track"
        ]
    },
    
    "TypeScript": {
        "courses": [
            "TypeScript Official Handbook",
            "Matt Pocock - TypeScript Tips",
            "Total TypeScript - Free Tutorials",
            "Net Ninja - TypeScript Tutorial"
        ],
        "projects": [
            "Migrate a JavaScript project to TypeScript",
            "Build a Type-Safe API Client",
            "Create a React App with TypeScript"
        ],
        "docs": "https://www.typescriptlang.org/docs/",
        "practice": []
    },
    
    # Frontend Frameworks
    "React": {
        "courses": [
            "React Official Tutorial",
            "freeCodeCamp - React Course for Beginners",
            "Scrimba - Learn React for Free",
            "Web Dev Simplified - React Hooks Course"
        ],
        "projects": [
            "Build a Movie Search App",
            "Create a Shopping Cart",
            "Make a Task Manager with Context API",
            "Build a Social Media Dashboard"
        ],
        "docs": "https://react.dev/",
        "practice": [
            "Frontend Mentor - React Projects"
        ]
    },
    
    "Vue.js": {
        "courses": [
            "Vue Mastery - Intro to Vue 3",
            "Vue.js Official Tutorial",
            "Net Ninja - Vue.js Tutorial",
            "freeCodeCamp - Vue.js Course"
        ],
        "projects": [
            "Build a Notes App",
            "Create a Recipe Finder",
            "Make a Pokédex with PokeAPI"
        ],
        "docs": "https://vuejs.org/guide/introduction.html",
        "practice": []
    },
    
    # Backend & APIs
    "Node.js": {
        "courses": [
            "freeCodeCamp - Node.js and Express Full Course",
            "Net Ninja - Node.js Crash Course",
            "Traversy Media - Node.js API Masterclass",
            "Node.js Official Guides"
        ],
        "projects": [
            "Build a RESTful API",
            "Create an Authentication System",
            "Make a Real-Time Chat App with Socket.io",
            "Build a File Upload Service"
        ],
        "docs": "https://nodejs.org/docs/latest/api/",
        "practice": []
    },
    
    "REST APIs": {
        "courses": [
            "freeCodeCamp - APIs for Beginners",
            "Postman Learning Center",
            "MDN - HTTP and APIs"
        ],
        "projects": [
            "Build a CRUD API",
            "Create API Documentation with Swagger",
            "Implement Rate Limiting",
            "Build a Webhook System"
        ],
        "docs": "https://restfulapi.net/",
        "practice": []
    },
    
    # Databases
    "SQL": {
        "courses": [
            "SQLBolt - Interactive SQL Tutorial",
            "Khan Academy - Intro to SQL",
            "Mode SQL Tutorial",
            "freeCodeCamp - SQL Full Course"
        ],
        "projects": [
            "Design a Database for E-commerce",
            "Write Complex JOIN Queries",
            "Optimize Slow Queries",
            "Build a Data Analytics Dashboard"
        ],
        "docs": "https://www.postgresql.org/docs/",
        "practice": [
            "LeetCode SQL Track",
            "HackerRank SQL Domain"
        ]
    },
    
    "MongoDB": {
        "courses": [
            "MongoDB University - Free Courses",
            "Net Ninja - MongoDB Tutorial",
            "freeCodeCamp - MongoDB Crash Course"
        ],
        "projects": [
            "Build a Blog Backend with MongoDB",
            "Create an Inventory System",
            "Design a Social Network Schema"
        ],
        "docs": "https://www.mongodb.com/docs/",
        "practice": []
    },
    
    # AI/ML
    "Machine Learning": {
        "courses": [
            "Andrew Ng - Machine Learning Specialization (Coursera)",
            "freeCodeCamp - Machine Learning for Everybody",
            "StatQuest - Machine Learning Fundamentals",
            "Google - Machine Learning Crash Course"
        ],
        "projects": [
            "Build a House Price Predictor",
            "Create a Movie Recommendation System",
            "Make a Spam Classifier",
            "Build a Sentiment Analyzer"
        ],
        "docs": "https://scikit-learn.org/stable/user_guide.html",
        "practice": [
            "Kaggle Competitions - Beginner Track"
        ]
    },
    
    "PyTorch": {
        "courses": [
            "PyTorch Official Tutorials",
            "Andrej Karpathy - Neural Networks: Zero to Hero",
            "freeCodeCamp - PyTorch for Deep Learning",
            "DeepLearning.AI - Deep Learning Specialization"
        ],
        "projects": [
            "Build MNIST Digit Classifier",
            "Create an Image Classification Model",
            "Make a Sentiment Analysis Model",
            "Build a Simple GAN"
        ],
        "docs": "https://pytorch.org/tutorials/",
        "practice": [
            "Kaggle - PyTorch Datasets"
        ]
    },
    
    "TensorFlow": {
        "courses": [
            "TensorFlow - Official Tutorials",
            "Laurence Moroney - TensorFlow for Beginners",
            "DeepLearning.AI - TensorFlow Developer Certificate"
        ],
        "projects": [
            "Build an Image Classifier",
            "Create a Time Series Forecaster",
            "Make an Object Detection Model"
        ],
        "docs": "https://www.tensorflow.org/tutorials",
        "practice": []
    },
    
    # DevOps & Cloud
    "Docker": {
        "courses": [
            "freeCodeCamp - Docker Tutorial for Beginners",
            "TechWorld with Nana - Docker Tutorial",
            "Docker Official Get Started Guide"
        ],
        "projects": [
            "Dockerize a Full Stack Application",
            "Create a Multi-Container Setup with Docker Compose",
            "Build Custom Docker Images",
            "Set Up CI/CD with Docker"
        ],
        "docs": "https://docs.docker.com/",
        "practice": []
    },
    
    "Kubernetes": {
        "courses": [
            "Kubernetes Official Tutorial",
            "TechWorld with Nana - Kubernetes Tutorial",
            "freeCodeCamp - Kubernetes Course"
        ],
        "projects": [
            "Deploy an App to Kubernetes",
            "Set Up Auto-Scaling",
            "Implement Rolling Updates"
        ],
        "docs": "https://kubernetes.io/docs/home/",
        "practice": []
    },
    
    "AWS": {
        "courses": [
            "freeCodeCamp - AWS Certified Cloud Practitioner",
            "AWS Skill Builder - Free Courses",
            "Stephane Maarek - AWS Certified Solutions Architect"
        ],
        "projects": [
            "Deploy a Static Website on S3",
            "Build a Serverless API with Lambda",
            "Set Up EC2 with Load Balancing",
            "Create a CI/CD Pipeline with CodePipeline"
        ],
        "docs": "https://docs.aws.amazon.com/",
        "practice": []
    },
    
    # Git & Version Control
    "Git": {
        "courses": [
            "freeCodeCamp - Git and GitHub for Beginners",
            "Atlassian Git Tutorials",
            "Git Official Documentation",
            "GitHub Learning Lab"
        ],
        "projects": [
            "Contribute to Open Source on GitHub",
            "Set Up a Git Workflow for a Team",
            "Practice Rebasing and Merging",
            "Resolve Merge Conflicts"
        ],
        "docs": "https://git-scm.com/doc",
        "practice": [
            "Learn Git Branching (Interactive)"
        ]
    },
    
    # Soft Skills & General
    "Problem Solving": {
        "courses": [
            "How to Think Like a Programmer",
            "CS50 - Harvard's Intro to Computer Science",
            "freeCodeCamp - Data Structures and Algorithms"
        ],
        "projects": [
            "Solve 50 LeetCode Easy Problems",
            "Complete Advent of Code",
            "Build a Sudoku Solver"
        ],
        "docs": "",
        "practice": [
            "LeetCode",
            "HackerRank",
            "CodeWars",
            "Project Euler"
        ]
    },
    
    "Communication": {
        "courses": [
            "Technical Writing - Google",
            "Presentation Skills - Coursera",
            "Communicating Technical Concepts"
        ],
        "projects": [
            "Write Technical Documentation for a Project",
            "Create a Blog Post Explaining a Concept",
            "Give a Tech Talk (record it)"
        ],
        "docs": "",
        "practice": []
    },
    
    # Testing
    "Unit Testing": {
        "courses": [
            "freeCodeCamp - Unit Testing in Python/JavaScript",
            "Test-Driven Development Tutorial"
        ],
        "projects": [
            "Write Tests for Your Projects",
            "Achieve 80%+ Code Coverage",
            "Practice TDD on a New Feature"
        ],
        "docs": "",
        "practice": []
    }
}


def get_resources_for_skill(skill_name):
    """
    Get learning resources for a specific skill
    
    Args:
        skill_name (str): Name of the skill
    
    Returns:
        dict: Resources (courses, projects, docs, practice)
    """
    # Try exact match first
    if skill_name in RESOURCE_DATABASE:
        return RESOURCE_DATABASE[skill_name]
    
    # Try fuzzy match
    skill_lower = skill_name.lower()
    for key in RESOURCE_DATABASE:
        if key.lower() in skill_lower or skill_lower in key.lower():
            return RESOURCE_DATABASE[key]
    
    # Return empty if not found
    return {
        "courses": [f"Search YouTube for '{skill_name} tutorial'"],
        "projects": [f"Build something with {skill_name}"],
        "docs": "",
        "practice": []
    }


def get_all_skills():
    """Return list of all skills with resources"""
    return list(RESOURCE_DATABASE.keys())