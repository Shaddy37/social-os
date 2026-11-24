import { db } from '../db/client';
import type { Order } from '../db/models';
import { getUser } from './userService';
import { log } from '../lib/log.js';
export function placeOrder(userId: string, items: { cents: number }[]): Order {
  const user = getUser(userId);
  const cents = items.reduce((s, i) => s + i.cents, 0);
  log('order for ' + user.id);
  return db.insert('orders', { userId, cents });
}
export function listOrders(userId: string): Order[] { return db.find('orders', { userId }); }
