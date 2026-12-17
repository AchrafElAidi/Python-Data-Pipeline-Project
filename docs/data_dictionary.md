# Data Dictionary

## orders.csv (Web shop), 1 row = 1 order line

| Column | Meaning | Suspected problems (verify them yourself!) |
|---|---|---|
| order_id | Order identifier | duplicates |
| customer_id | FK to customers | ids that do not exist in customers |
| product_id | FK to products | ids that do not exist in products |
| order_date | Date of the order | two formats, invalid text, future date |
| quantity | Units ordered | negative, missing |
| unit_price_paid | Price paid per unit | zero |
| status | Order state | mixed casing |

## customers.json (CRM), 1 row = 1 customer

| Column | Meaning | Suspected problems |
|---|---|---|
| customer_id | Identifier | duplicate customer |
| first_name, last_name | Names | spaces, mixed casing |
| email | Contact | null, empty string |
| country | Country | codes and spellings: many variants for the same country |
| signup_date | Registration date | two formats |
| gender | Gender | M/F/male/female/null/n/a |

## products.csv (ERP), 1 row = 1 product

| Column | Meaning | Suspected problems |
|---|---|---|
| product_id | Identifier | duplicate row |
| product_name | Name | spaces, upper case |
| category | Category | mixed casing, missing |
| unit_price | List price | `$` symbol, missing |

## Relationships

```
customers 1 --- * orders * --- 1 products
```
