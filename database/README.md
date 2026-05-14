# Database - ToolShop

## Thong tin
- **Database**: toolshop_db
- **Engine**: MySQL 8.x
- **Charset**: utf8mb4

## Cach import lai du lieu

### Dung MySQL Workbench
Mo MySQL Workbench -> Server -> Data Import -> Import from Self-Contained File -> chon file `toolshop_db.sql`

### Dung lenh
```bash
mysql -u root -p < database/toolshop_db.sql
```

## Cau truc chinh
- `shop_product` - San pham
- `shop_category` - Danh muc
- `shop_order` / `shop_orderitem` - Don hang
- `shop_loyaltypoint` - Diem tich luy
- `shop_spinticket` / `shop_spinhistory` - Vong quay may man
- `shop_userprofile` - Ho so nguoi dung
- `auth_user` - Tai khoan dang nhap
