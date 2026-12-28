-- Write your query below
with crimson_orders as(
    select * from orders o where o.com_id = (select com_id from company where name='CRIMSON')
)

select sp.name from sales_person sp 
left join crimson_orders co 
on sp.sales_id=co.sales_id
where co.order_id is null; 