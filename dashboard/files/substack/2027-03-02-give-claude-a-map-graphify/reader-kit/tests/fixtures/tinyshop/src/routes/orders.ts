import { placeOrder, listOrders } from '../services/orderService';
import { formatMoney } from '@/lib/money';
// import { oldCart } from '../utils/legacy';   (commented out: not a real import)
export const ordersRouter = {
  post: (body: any) => placeOrder(body.userId, body.items),
  get: (userId: string) => listOrders(userId).map((o) => ({ ...o, total: formatMoney(o.cents) })),
};
