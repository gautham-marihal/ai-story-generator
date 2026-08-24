# 📚 AI Storybook Generator

> **Create personalized children's stories with AI-generated illustrations — in seconds.**

AI Storybook Generator is a simple and interactive **Streamlit application** that uses OpenAI models to turn a user's story idea into a short, age-appropriate children's story and a colorful illustration.

Whether you want a story about a brave rabbit, a magical forest, a curious child, or an adventure in space, simply enter an idea, choose an age group, and let AI create a complete mini storybook experience.

---

## ✨ Features

* 📝 **AI Story Generation**
  Generate original children's stories from a simple text prompt.

* 🎯 **Age-Appropriate Stories**
  Choose from:

  * Elementary — ages 6–10
  * Middle School — ages 11–13
  * High School — ages 14–18

* 📖 **200–300 Word Stories**
  Stories are generated with a short, readable format suitable for young readers.

* 💡 **Moral-Based Storytelling**
  The AI is instructed to create stories that are fun, engaging, and contain a meaningful moral or lesson.

* 🎨 **AI-Generated Illustrations**
  The application creates a colorful children's-book-style illustration based on the generated story.

* ⚡ **Interactive Streamlit UI**
  A clean web interface allows users to generate stories without needing to interact with the API directly.

* 🔐 **Environment-Based API Configuration**
  API credentials are loaded through environment variables rather than being hard-coded into the application.

---

## 🖼️ How It Works

The application follows a simple two-stage AI workflow:

```text
                ┌──────────────────────┐
                │   User enters idea   │
                │  + selects age group │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │   OpenAI Text Model  │
                │                      │
                │ Generates a 200–300  │
                │ word children's story│
                └──────────┬───────────┘
                           │
                           ▼
                    Generated Story
                           │
                           │ First sentence
                           ▼
                ┌──────────────────────┐
                │ OpenAI Image Model   │
                │                      │
                │ Children's book      │
                │ illustration         │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │   Complete Storybook │
                │                      │
                │   📖 Story + 🎨 Art  │
                └──────────────────────┘
```

---

## 🛠️ Tech Stack

| Technology        | Purpose                       |
| ----------------- | ----------------------------- |
| **Python**        | Core programming language     |
| **Streamlit**     | Web application interface     |
| **OpenAI API**    | Story and image generation    |
| **python-dotenv** | Loading environment variables |
| **Base64**        | Decoding generated image data |

---

## 📂 Project Structure

```text
ai-story-generator/
│
├── code.py             # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
└── .env                # API key configuration (not committed)
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/gautham-marihal/ai-story-generator.git
cd ai-story-generator
```

### 2. Create a virtual environment

Creating a virtual environment keeps the project dependencies isolated from your system Python installation.

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

The current project requirements include Streamlit, `python-dotenv`, and the OpenAI Python SDK.

---

### 4. Configure your OpenAI API key

Create a file named `.env` in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

**Important:** Never commit your `.env` file or expose your API key publicly.

Add `.env` to your `.gitignore`:

```gitignore
.env
venv/
__pycache__/
```

---

### 5. Run the application

Start the Streamlit application with:

```bash
streamlit run code.py
```

Streamlit will provide a local URL where you can open the application in your browser.

---

## 🎮 How to Use

### Step 1 — Enter a story idea

Describe what you want the story to be about.

Example:

```text
A brave rabbit who learns the value of teamwork.
```

### Step 2 — Choose an age group

Select the intended audience:

```text
Elementary (6–10)
Middle School (11–13)
High School (14–18)
```

### Step 3 — Generate the story

Click:

```text
✨ Generate Story
```

The application sends your prompt and selected age group to the OpenAI API and generates a short children's story.

### Step 4 — Generate the illustration

After the story is generated, the application uses the story's opening sentence as the basis for a children's-book-style illustration.

The result is displayed directly below the story.

---

## 🧠 Prompting Approach

The application uses a dedicated system prompt to guide the text model toward consistent children's storytelling.

The generated story is instructed to be:

* Suitable for the selected age group
* Fun and engaging
* Short and readable
* Approximately 200–300 words
* Built around a meaningful moral

This approach helps transform a simple user idea into a structured story rather than returning a generic piece of text.

For example:

**Input**

```text
A small turtle who wants to win a race.
```

**Possible direction**

```text
A young turtle discovers that success isn't always
about being the fastest — persistence, patience,
and believing in yourself matter too.
```

---

## 🎨 Illustration Generation

The application takes the first sentence of the generated story and uses it as the basis for the illustration prompt.

Conceptually, the image prompt follows this pattern:

```text
Children's book illustration,
<story opening>,
colourful,
friendly
```

This is intended to create an illustration that feels appropriate for a children's storybook.

---

## 🔑 Environment Variables

The application expects the following environment variable:

| Variable         | Description         |
| ---------------- | ------------------- |
| `OPENAI_API_KEY` | Your OpenAI API key |

Example:

```env
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx
```

Keep credentials private and use environment variables or a secure secrets manager in deployed environments.

---

## ⚠️ Important Notes

### API Usage

This application makes API requests to OpenAI for content generation. API usage may incur costs depending on your OpenAI account, selected models, and usage.

### Model Availability

The exact model configuration is defined in `code.py`. Model names and API capabilities can change over time, so make sure the models used by the application are available to your OpenAI account and supported by the API version you are using.

### Image Generation

Image generation can occasionally fail because of API errors, configuration issues, rate limits, or unavailable model capabilities. The application includes error handling and displays a message when image generation is unsuccessful.

---

## 🛡️ Security

Never expose your API key directly in source code.

### ❌ Do not do this

```python
client = OpenAI(api_key="sk-your-secret-key")
```

### ✅ Use environment variables

```python
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)
```

Also make sure `.env` is included in `.gitignore`.

If an API key is accidentally committed to GitHub, revoke or rotate it immediately.

---

## 💡 Example Prompts

Try prompts such as:

```text
A shy dragon who learns to make friends.
```

```text
A little astronaut who gets lost on the moon.
```

```text
A penguin who discovers the importance of helping others.
```

```text
A young wizard who learns that honesty is more powerful than magic.
```

```text
A clever fox who learns why sharing is important.
```

---

## 🌟 Why This Project?

Traditional story generation can require creativity, time, and effort. This project demonstrates how generative AI can make personalized storytelling accessible through a simple interface.

It also showcases an important multimodal AI workflow:

```text
User Input
    ↓
Text Generation
    ↓
Story
    ↓
Visual Prompt
    ↓
Image Generation
    ↓
Illustrated Story
```

The project can serve as a starting point for experimenting with **AI applications, prompt engineering, multimodal generation, and Streamlit development**.

---

## 🔮 Future Improvements

Several enhancements could make the application even more powerful:

* 📚 Generate a complete multi-page storybook
* 👧 Add more detailed reading-level controls
* 🎭 Let users select story genres such as fantasy, adventure, comedy, or mystery
* 🧑‍🚀 Add customizable characters and character descriptions
* 🎨 Generate an illustration for every story section or page
* 🔊 Add AI-generated narration and text-to-speech
* 🌍 Support multiple languages
* 💾 Allow users to download stories as PDF or EPUB
* 📖 Create a reusable storybook library
* 🖼️ Improve consistency of characters across multiple illustrations
* ☁️ Deploy the application for public access
* 🧪 Add automated tests and stronger API error handling

---

## 🤝 Contributing

Contributions are welcome!

A typical workflow is:

```bash
# Fork the repository

# Create a feature branch
git checkout -b feature/my-new-feature

# Make your changes

# Commit your changes
git add .
git commit -m "Add my new feature"

# Push your branch
git push origin feature/my-new-feature
```

Then open a Pull Request describing your changes.

---

## 🐛 Troubleshooting

### `OPENAI_API_KEY` is missing

Make sure your `.env` file exists in the project directory and contains:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

Then restart Streamlit.

### Dependencies are missing

Run:

```bash
pip install -r requirements.txt
```

### The application does not start

Make sure you are running:

```bash
streamlit run code.py
```

and that your virtual environment is activated.

### Image generation fails

Check:

* Your OpenAI API key is valid
* Your account has access to the required image-generation capability
* Your API usage limits have not been reached
* The model/API configuration in `code.py` is current

---

## 📜 License

This project does not currently specify a license.

If you intend to make the repository open source, consider adding an appropriate license such as the **MIT License** and including a `LICENSE` file.

---

## 👨‍💻 Author

**Gautham Marihal**

GitHub:
https://github.com/gautham-marihal

Project:
https://github.com/gautham-marihal/ai-story-generator

---

## ⭐ Support the Project

If you find this project useful or interesting, consider giving the repository a ⭐ on GitHub.

Your feedback, ideas, and contributions are welcome!

---

## 📌 Project Summary

**AI Storybook Generator** combines **generative text AI + generative image AI + Streamlit** to turn a simple idea into a personalized children's story with an accompanying illustration.

> **Imagine it. Write it. Illustrate it. ✨📖🎨**
