import { log } from '../lib/log';
const rows: Record<string, any[]> = {};
export const db = {
  insert(t: string, r: any) { (rows[t] ||= []).push(r); log('insert ' + t); return r; },
  find(t: string, q: any) { return (rows[t] || []).filter((r) => Object.entries(q).every(([k, v]) => r[k] === v)); },
  findOne(t: string, q: any) { return this.find(t, q)[0]; },
};
