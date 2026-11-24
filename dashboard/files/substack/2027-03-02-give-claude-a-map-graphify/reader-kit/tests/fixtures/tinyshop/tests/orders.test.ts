import { placeOrder } from '../src/services/orderService';
import { formatMoney } from '../src/lib/money';
placeOrder('u1', [{ cents: 500 }]); formatMoney(500);
