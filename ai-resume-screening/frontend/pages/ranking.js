import { useState, useEffect } from 'react';
import Link from 'next/link';
import { useRouter } from 'next/router';
import { matchResumes, getCandidateDetail } from '../services/api';

export default function Ranking() {
  const router = useRouter();
  const { jobId } = router.query;
  const [candidates, setCandidates] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [selectedCandidate, setSelectedCandidate] = useState(null);
  const [detailLoading, setDetailLoading] = useState(false);

  useEffect(() => {
    if (jobId) {
      fetchRankedCandidates();
    }
  }, [jobId]);

  const fetchRankedCandidates = async () => {
    try {
      const response = await matchResumes(parseInt(jobId));
      setCandidates(response.data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Error fetching ranked candidates');
    } finally {
      setLoading(false);
    }
  };

  const handleViewDetail = async (resumeId) => {
    setDetailLoading(true);
    try {
      const response = await getCandidateDetail(resumeId, parseInt(jobId));
      setSelectedCandidate(response.data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Error fetching candidate details');
    } finally {
      setDetailLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-6xl mx-auto px-4 py-12">
        <Link href="/">
          <a className="text-blue-600 hover:text-blue-800 mb-6 inline-block">← Back to Dashboard</a>
        </Link>

        <h1 className="text-3xl font-bold text-gray-900 mb-6">Candidate Ranking</h1>

        {error && (
          <div className="mb-4 p-4 bg-red-100 text-red-700 rounded-md">
            {error}
          </div>
        )}

        {loading ? (
          <div className="text-center text-gray-600">Loading ranked candidates...</div>
        ) : candidates.length === 0 ? (
          <div className="text-center text-gray-600">
            No candidates found. <Link href="/upload"><a className="text-blue-600">Upload resumes</a></Link> and <Link href="/job"><a className="text-blue-600">create a job</a></Link> first.
          </div>
        ) : (
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            <div className="lg:col-span-1">
              <div className="bg-white rounded-lg shadow-md overflow-hidden">
                <div className="bg-blue-600 text-white p-4">
                  <h2 className="text-xl font-bold">Rankings</h2>
                </div>
                <div className="divide-y">
                  {candidates.map((candidate, index) => (
                    <button
                      key={candidate.resume_id}
                      onClick={() => handleViewDetail(candidate.resume_id)}
                      className="w-full text-left px-4 py-3 hover:bg-gray-50 transition"
                    >
                      <div className="flex items-center justify-between">
                        <div>
                          <div className="font-bold text-gray-900">#{index + 1}</div>
                          <div className="text-sm text-gray-600 truncate">{candidate.filename}</div>
                        </div>
                        <div className="text-right">
                          <div className="text-lg font-bold text-blue-600">{candidate.match_score}%</div>
                        </div>
                      </div>
                    </button>
                  ))}
                </div>
              </div>
            </div>

            <div className="lg:col-span-2">
              {selectedCandidate ? (
                <div className="bg-white rounded-lg shadow-md p-8">
                  <h2 className="text-2xl font-bold text-gray-900 mb-4">
                    {selectedCandidate.resume.filename}
                  </h2>

                  <div className="mb-6">
                    <h3 className="text-lg font-bold text-gray-900 mb-2">Match Score</h3>
                    <div className="text-3xl font-bold text-blue-600">
                      {selectedCandidate.match.match_score}%
                    </div>
                  </div>

                  <div className="mb-6">
                    <h3 className="text-lg font-bold text-gray-900 mb-2">Explanation</h3>
                    <p className="text-gray-700">{selectedCandidate.match.explanation}</p>
                  </div>

                  <div className="mb-6">
                    <h3 className="text-lg font-bold text-gray-900 mb-2">Parsed Resume Data</h3>
                    {selectedCandidate.parsed_data && (
                      <div className="bg-gray-50 p-4 rounded-md">
                        {selectedCandidate.parsed_data.name && (
                          <p className="text-gray-700 mb-2">
                            <strong>Name:</strong> {selectedCandidate.parsed_data.name}
                          </p>
                        )}
                        {selectedCandidate.parsed_data.email && (
                          <p className="text-gray-700 mb-2">
                            <strong>Email:</strong> {selectedCandidate.parsed_data.email}
                          </p>
                        )}
                        {selectedCandidate.parsed_data.skills && selectedCandidate.parsed_data.skills.length > 0 && (
                          <p className="text-gray-700 mb-2">
                            <strong>Skills:</strong> {selectedCandidate.parsed_data.skills.join(', ')}
                          </p>
                        )}
                      </div>
                    )}
                  </div>
                </div>
              ) : (
                <div className="bg-white rounded-lg shadow-md p-8 text-center text-gray-600">
                  Select a candidate to view details
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
