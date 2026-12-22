export interface TranscriptionJob {
  job_id: string;
  audio_path: string;
  name: string | null;
  status: "queued" | "processing" | "complete" | "failed";
  progress: number;
  detected_language: string | null;
  duration_seconds: number | null;
  segments_count: number;
  words_count: number;
  error: string | null;
  created_at: string;
  updated_at: string;
}

export interface TranscriptWord {
  start: number;
  end: number;
  text: string;
  confidence: number | null;
}

export interface Transcript {
  job_id: string;
  language: string | null;
  detected_language: string | null;
  status: string;
  words: TranscriptWord[];
  segments_count: number;
  words_count: number;
  created_at: string;
  updated_at: string;
}
