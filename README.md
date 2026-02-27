# 🎨 AI Logo Generator – Local Stable Diffusion Version

An AI-powered multi-step logo generation web application built using Streamlit and local Stable Diffusion (v1.5).

This version runs fully on a local GPU without using external image generation APIs.

--------------------------------------------------------------------

🚀 PROJECT OVERVIEW

This application allows users to:

• Select business type  
• Enter company details  
• Define brand preferences  
• Generate AI-based logo designs locally  
• Download generated logos  
• Submit feedback  

Unlike the previous API-based version, this system performs local inference using a diffusion model running directly on GPU.

--------------------------------------------------------------------

🧠 ARCHITECTURE OVERVIEW

User Input (Streamlit UI)
        ↓
Structured Data Collection
        ↓
Prompt Construction (Backend Logic)
        ↓
Stable Diffusion v1.5 (Local GPU Inference)
        ↓
Generated Image (PIL)
        ↓
Display + Download
        ↓
Feedback Stored (JSON)

--------------------------------------------------------------------

🏗 SYSTEM DESIGN

The project follows clear separation of concerns:

• app.py  
  → Frontend (UI Layer)

• utils/api_client.py  
  → Inference Engine (Model loading + Prompt building + Image generation)

• experiments/  
  → Sandbox for testing scripts (not used in production)

• outputs/  
  → Generated image storage (ignored in Git)

• data/  
  → Feedback storage

--------------------------------------------------------------------

⚙ TECH STACK

• Python 3.11+  
• Streamlit  
• PyTorch  
• HuggingFace Diffusers  
• Stable Diffusion v1.5  
• Pillow  
• JSON (local feedback storage)

--------------------------------------------------------------------

💻 HARDWARE REQUIREMENTS

This local version requires:

• NVIDIA GPU with CUDA support  
• Minimum 4GB VRAM (tested on GTX 1050 4GB)  
• 8GB+ system RAM recommended  

Important:
This version is NOT suitable for Streamlit Cloud free deployment because:

• No GPU support  
• Limited RAM  
• Model size is approximately 4GB  

--------------------------------------------------------------------

📂 PROJECT STRUCTURE

ai-logo-generator-local/

│ app.py  
│ requirements.txt  
│ README.md  

│ utils/  
│    └── api_client.py  

│ assets/  

│ data/  

│ experiments/     (Sandbox scripts – not production)  
│ outputs/         (Generated images – ignored in Git)

--------------------------------------------------------------------

🧪 LOCAL SETUP INSTRUCTIONS

1. Clone Repository

   git clone <your-repo-url>  
   cd ai-logo-generator-local  

2. Create Virtual Environment

   python -m venv venv  
   venv\Scripts\activate  

3. Install Dependencies

   pip install -r requirements.txt  

4. Run Application

   streamlit run app.py  

--------------------------------------------------------------------

🧠 FIRST RUN BEHAVIOR

On first generation:

• Model weights (~4GB) will load  
• May take 2–3 minutes  
• Model is cached in memory  

Subsequent generations:

• 30–60 seconds depending on GPU  
• No model reload  

--------------------------------------------------------------------

🔄 CACHING MECHANISM

The model pipeline is cached using Streamlit’s resource caching.

This prevents:

• Re-downloading weights  
• Re-initializing the model  
• Re-loading pipeline each time  

Note:
Caching reduces load time.
Inference speed still depends on GPU performance.

--------------------------------------------------------------------

📝 FEEDBACK SYSTEM

User ratings and feedback are stored locally in:

data/feedback.json

For production deployment, this should be replaced with:

• PostgreSQL  
• MongoDB  
• Firebase  
• or any scalable database  

--------------------------------------------------------------------

⚠ KNOWN LIMITATIONS

• Inference time depends on GPU capability  
• 4GB VRAM limits resolution to 512x512  
• Not optimized for real-time generation  
• Not cloud-deployable without GPU backend  
• Model not fine-tuned specifically for logos  

--------------------------------------------------------------------

🔮 FUTURE IMPROVEMENTS

• FastAPI backend for scalable GPU hosting  
• LoRA fine-tuning for logo-specific training  
• Database-backed feedback storage  
• Multi-image batch generation  
• Ranking engine using collected feedback  

--------------------------------------------------------------------

📌 ENGINEERING FOCUS OF THIS VERSION

• Local diffusion model integration  
• Prompt normalization layer  
• Industry-to-symbol mapping  
• Memory optimization (attention slicing)  
• Clean modular architecture  
• Deployment constraint awareness  

--------------------------------------------------------------------

👨‍💻 AUTHOR

Adarsh K K  
AI Intern – AI Logo Generation System  

Built as part of hands-on learning in:

• Generative AI  
• Diffusion models  
• Prompt engineering  
• GPU-based local inference  
• Production system structuring  

--------------------------------------------------------------------

✨ FINAL NOTE

This system demonstrates a fully local generative AI pipeline without dependency on paid APIs.

It is designed for educational, prototyping, and controlled demo environments.

“Systems become powerful when structure replaces chaos.”


