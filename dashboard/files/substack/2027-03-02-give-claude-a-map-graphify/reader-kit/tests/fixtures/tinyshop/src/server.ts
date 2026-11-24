import { ordersRouter } from './routes/orders';
import { usersRouter } from './routes/users';
import { log } from '@/lib/log';
export function startServer(port: number) {
  log('listening on ' + port);
  return [ordersRouter, usersRouter];
}
