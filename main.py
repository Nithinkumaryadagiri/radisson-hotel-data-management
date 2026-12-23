def dedupe_guests(rows):
    seen={}
    for r in rows:
        key=r["email"].strip().lower()
        if key not in seen: seen[key]={**r,"stays":r["stays"]}
        else: seen[key]["stays"]+=r["stays"]
    return list(seen.values())
def revenue_kpis(rooms_sold, rooms_available, room_revenue):
    occ=rooms_sold/rooms_available if rooms_available else 0
    adr=room_revenue/rooms_sold if rooms_sold else 0
    return {"occupancy_pct":round(100*occ,1),"adr":round(adr,2),"revpar":round(occ*adr,2)}
def reconcile(source_total, warehouse_total, tolerance=0.01):
    diff=abs(source_total-warehouse_total)
    return {"diff":round(diff,2),"ok":diff<=tolerance*max(1,source_total)}
def demo():
    guests=dedupe_guests([{"email":"A@x.com","stays":2},{"email":"a@x.com","stays":1},{"email":"b@x.com","stays":4}])
    print(guests); print(revenue_kpis(168,200,18480)); print(reconcile(18480,18465))
if __name__=="__main__": demo()
