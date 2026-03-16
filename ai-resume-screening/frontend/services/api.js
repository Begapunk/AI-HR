import axios from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const uploadResume = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  return api.post('/resumes/upload-resume', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
};

export const createJob = async (title, description) => {
  return api.post('/jobs/create-job', { title, description });
};

export const matchResumes = async (jobId) => {
  return api.post('/match/match-resumes', { job_id: jobId });
};

export const getCandidates = async () => {
  return api.get('/resumes/candidates');
};

export const getCandidateDetail = async (resumeId, jobId) => {
  return api.get(`/match/candidate-detail/${resumeId}/${jobId}`);
};

export const getJobs = async () => {
  return api.get('/jobs/jobs');
};

export default api;
