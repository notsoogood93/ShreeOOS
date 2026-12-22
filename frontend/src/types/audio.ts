export interface AudioMetadata {
  path: string;
  duration_seconds: number;
  sample_rate: number;
  channels: number;
  format_name: string;
}

export interface WaveformResult {
  path: string;
  width: number;
  peaks: number[];
  duration_seconds: number;
  sample_rate: number;
}

export interface UploadResult {
  path: string;
  name: string;
  metadata?: AudioMetadata;
  inspect_error?: string;
}

export interface ApiError {
  error: string;
  code: string;
}
