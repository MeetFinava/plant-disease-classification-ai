// Empty means "same origin" (production container) or the Vite dev proxy.
const BASE = (import.meta.env.VITE_API_URL || '').replace(/\/$/, '');
const MAX_SIDE = 1024;

async function request(path, options) {
  let response;
  try {
    response = await fetch(`${BASE}${path}`, options);
  } catch (error) {
    if (error.name === 'AbortError') throw error;
    throw new ApiError('offline');
  }
  if (!response.ok) {
    const codes = { 400: 'invalid', 413: 'tooLarge', 503: 'unavailable' };
    throw new ApiError(codes[response.status] || 'server');
  }
  return response.json();
}

export class ApiError extends Error {
  constructor(code) {
    super(code);
    this.code = code;
  }
}

export const getModel = () => request('/api/model');
export const getMetrics = () => request('/api/metrics');

// Phone photos are often 5-10 MB while the model only needs a small image.
async function shrink(file) {
  try {
    const bitmap = await createImageBitmap(file, { imageOrientation: 'from-image' });
    const scale = MAX_SIDE / Math.max(bitmap.width, bitmap.height);
    if (scale >= 1) return file;
    const canvas = document.createElement('canvas');
    canvas.width = Math.round(bitmap.width * scale);
    canvas.height = Math.round(bitmap.height * scale);
    canvas.getContext('2d').drawImage(bitmap, 0, 0, canvas.width, canvas.height);
    const blob = await new Promise((resolve) => canvas.toBlob(resolve, 'image/jpeg', 0.92));
    return blob || file;
  } catch {
    return file; // Let the server decide whether the file is usable.
  }
}

export async function predict(file, crop, signal) {
  const form = new FormData();
  form.append('file', await shrink(file), 'leaf.jpg');
  if (crop) form.append('crop', crop);
  return request('/api/predict', { method: 'POST', body: form, signal });
}
