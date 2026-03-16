import Link from 'next/link';

export default function Dashboard() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">
            AI Resume Screening System
          </h1>
          <p className="text-xl text-gray-600">
            Efficiently match candidates to job descriptions using AI embeddings
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          <Link href="/upload">
            <div className="bg-white rounded-lg shadow-lg p-8 hover:shadow-xl transition cursor-pointer">
              <div className="text-3xl mb-4">📄</div>
              <h2 className="text-2xl font-bold text-gray-900 mb-2">Upload Resumes</h2>
              <p className="text-gray-600">
                Upload candidate resumes in PDF or DOCX format. Our system will parse and store them automatically.
              </p>
            </div>
          </Link>

          <Link href="/candidates">
            <div className="bg-white rounded-lg shadow-lg p-8 hover:shadow-xl transition cursor-pointer">
              <div className="text-3xl mb-4">👥</div>
              <h2 className="text-2xl font-bold text-gray-900 mb-2">View Candidates</h2>
              <p className="text-gray-600">
                Browse all uploaded resumes and view their parsed information.
              </p>
            </div>
          </Link>

          <Link href="/job">
            <div className="bg-white rounded-lg shadow-lg p-8 hover:shadow-xl transition cursor-pointer">
              <div className="text-3xl mb-4">💼</div>
              <h2 className="text-2xl font-bold text-gray-900 mb-2">Create Job</h2>
              <p className="text-gray-600">
                Create a new job description for matching candidates.
              </p>
            </div>
          </Link>

          <Link href="/ranking">
            <div className="bg-white rounded-lg shadow-lg p-8 hover:shadow-xl transition cursor-pointer">
              <div className="text-3xl mb-4">🏆</div>
              <h2 className="text-2xl font-bold text-gray-900 mb-2">Candidate Ranking</h2>
              <p className="text-gray-600">
                View ranked candidates based on their match score with the job description.
              </p>
            </div>
          </Link>
        </div>
      </div>
    </div>
  );
}
