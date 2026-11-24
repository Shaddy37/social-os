import { db } from '../db/client';
import type { User } from '../db/models';
export function getUser(id: string): User { return db.findOne('users', { id }); }
