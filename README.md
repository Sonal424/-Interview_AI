# Interview AI

An intelligent interview platform powered by AI that helps users prepare for interviews through interactive sessions, real-time feedback, and adaptive learning.

## 🌟 Features

- **AI-Powered Interviews**: Interactive interview sessions using Google Gemini API
- **Real-Time Feedback**: Instant feedback on answers with NLP analysis
- **User Authentication**: Secure user management and session tracking
- **Interview Analytics**: Detailed performance metrics and progress tracking
- **PDF Parsing**: Support for uploading and parsing interview materials
- **Responsive Design**: Modern UI built with Next.js and Tailwind CSS

## 🛠️ Tech Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: Configured for SQL operations
- **AI/ML**:
  - Google Gemini API for interview generation and evaluation
  - NLP Service for text analysis
- **Authentication**: JWT-based authentication
- **API Documentation**: Built-in Swagger/OpenAPI

### Frontend
- **Framework**: Next.js 14+ with TypeScript
- **Styling**: Tailwind CSS
- **UI Components**: Custom component library
- **Routing**: App Router with nested layouts
- **Authentication**: Clerk integration

## 📁 Project Structure

```
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── routers/          # API route handlers
│   │   │   └── dependencies/      # Dependency injection
│   │   ├── core/
│   │   │   ├── config.py         # Configuration management
│   │   │   └── database.py       # Database setup
│   │   ├── models/               # Data models
│   │   ├── services/             # Business logic
│   │   │   ├── gemini_service.py # AI interview generation
│   │   │   ├── llm_service.py    # LLM operations
│   │   │   ├── nlp_service.py    # NLP analysis
│   │   │   └── pdf_parser.py     # PDF processing
│   │   └── main.py               # FastAPI app
│   ├── requirements.txt          # Python dependencies
│   └── test_*.py                 # Test files
│
├── frontend/
│   ├── src/
│   │   ├── app/                  # Next.js app router
│   │   │   ├── dashboard/        # User dashboard
│   │   │   ├── interview/        # Interview pages
│   │   │   ├── sign-in/          # Authentication
│   │   │   └── sign-up/
│   │   ├── components/           # Reusable components
│   │   └── lib/                  # Utilities
│   ├── public/                   # Static assets
│   ├── package.json              # NPM dependencies
│   └── next.config.ts            # Next.js configuration
│
└── README.md                      # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Node.js 18+
- Google Gemini API key
- Clerk authentication credentials (for frontend)

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables in `.env`:
```
GEMINI_API_KEY=your_gemini_api_key
DATABASE_URL=your_database_url
JWT_SECRET=your_jwt_secret
```

5. Run the server:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`
API docs: `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Set up environment variables in `.env.local`:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=your_clerk_key
CLERK_SECRET_KEY=your_clerk_secret
```

4. Run the development server:
```bash
npm run dev
```

The application will be available at `http://localhost:3000`

## 📚 API Endpoints

### Users
- `POST /api/users/register` - Register a new user
- `GET /api/users/me` - Get current user profile
- `PUT /api/users/me` - Update user profile

### Interviews
- `POST /api/interviews/start` - Start a new interview session
- `GET /api/interviews/{session_id}` - Get interview details
- `POST /api/interviews/{session_id}/answer` - Submit an answer
- `GET /api/interviews/{session_id}/feedback` - Get feedback

## 🔐 Authentication

The application uses:
- **Backend**: JWT token-based authentication
- **Frontend**: Clerk for user management and sign-in/sign-up

## 📊 Database Models

- **User**: User account and profile information
- **Session**: Interview session tracking
- **Question**: Interview questions
- **Feedback**: Performance feedback and analysis

## 🧪 Testing

Run backend tests:
```bash
python -m pytest
```

## 📝 Environment Variables

### Backend (.env)
```
GEMINI_API_KEY=<your_gemini_api_key>
DATABASE_URL=<your_database_url>
JWT_SECRET=<your_jwt_secret>
DEBUG=true
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=<your_clerk_key>
CLERK_SECRET_KEY=<your_clerk_secret>
```

## 🤝 Contributing

1. Create a feature branch (`git checkout -b feature/amazing-feature`)
2. Commit your changes (`git commit -m 'Add amazing feature'`)
3. Push to the branch (`git push origin feature/amazing-feature`)
4. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Contributors

- Sonal424

## 📞 Support

For support, email support@interviewai.com or open an issue on GitHub.

## 🎯 Roadmap

- [ ] Mobile app version
- [ ] Video interview support
- [ ] Advanced analytics dashboard
- [ ] Integration with LinkedIn
- [ ] Multiple language support
- [ ] Scheduled mock interviews

---

**Made with ❤️ for interview preparation**
