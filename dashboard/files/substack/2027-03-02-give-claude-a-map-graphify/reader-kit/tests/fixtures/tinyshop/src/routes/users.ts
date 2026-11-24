import { getUser } from '../services/userService';
export const usersRouter = { get: (id: string) => getUser(id) };
