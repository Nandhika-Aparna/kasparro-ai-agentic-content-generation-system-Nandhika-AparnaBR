# **GlowBoost Multi-Agent FAQ System**

An agentic AI pipeline that transforms raw product data into a structured, dermatologically-grounded FAQ dashboard.

## **🚀 Quick Start**

### **1\. Environment Setup**

Ensure you have Python 3.8+ installed.

\# Create and activate virtual environment  
python \-m venv venv  
source venv/bin/activate  \# macOS/Linux  
\# venv\\Scripts\\activate   \# Windows

\# Install dependencies  
pip install pydantic openai python-dotenv

### **2\. Configuration**

Create a .env file in the root directory:

OPENAI\_API\_KEY=your\_openai\_api\_key\_here

### **3\. Run the Pipeline**

Execute the master orchestrator to generate the knowledge base.

python run\_pipeline.py

This generates faq\_page.json, which contains the questions from the **Inquisitor Agent** and verified answers from the **Researcher Agent**.

## **🏗️ System Architecture**

* **Inquisitor Agent**: Generates 15+ diverse customer queries based on product categories (Safety, Usage, Comparison).  
* **Researcher Agent**: Performs intent-based matching against the Product model to ensure answers are grounded in facts.  
* **Frontend Dashboard**: A React-based "Liquid Glow" UI that dynamically loads the agent output and provides real-time search/filtering.

## **💻 Frontend Integration**

To view the data in the dashboard:

1. Ensure faq\_page.json is moved to your React src/ folder.  
2. Run the development server:

npm install  
npm run dev

## **🧪 Verification**

* **Search**: Test the search bar with keywords like "night" or "sensitive".  
* **Grounding**: Look for the "Grounded in Product Data" badge, which signifies the Researcher Agent successfully mapped the answer to the source data.