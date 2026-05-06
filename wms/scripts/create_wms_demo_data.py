import frappe
from frappe.utils import today, add_days, now_datetime

zones = [
    {
        "zone_code": "Z-RECV",
        "zone_name": "Receiving Bay",
        "zone_type": "Receiving",
        "temperature_zone": "Ambient",
        "max_capacity_kg": 5000,
        "priority": 1,
        "is_active": 1,
        "warehouse": "Stores - Your Company"
    },
    {
        "zone_code": "Z-BULK",
        "zone_name": "Bulk Storage",
        "zone_type": "Storage",
        "temperature_zone": "Ambient",
        "max_capacity_kg": 20000,
        "priority": 2,
        "is_active": 1,
        "warehouse": "Stores - Your Company"
    },
    {
        "zone_code": "Z-PICK",
        "zone_name": "Picking Zone",
        "zone_type": "Picking",
        "temperature_zone": "Ambient",
        "max_capacity_kg": 8000,
        "priority": 3,
        "is_active": 1,
        "warehouse": "Stores - Your Company"
    },
    {
        "zone_code": "Z-COLD",
        "zone_name": "Cold Storage",
        "zone_type": "Storage",
        "temperature_zone": "Cold",
        "max_capacity_kg": 3000,
        "priority": 4,
        "is_active": 1,
        "warehouse": "Stores - Your Company"
    },
    {
        "zone_code": "Z-DISP",
        "zone_name": "Dispatch Staging",
        "zone_type": "Dispatch",
        "temperature_zone": "Ambient",
        "max_capacity_kg": 4000,
        "priority": 5,
        "is_active": 1,
        "warehouse": "Stores - Your Company"
    }
]def create_demo_data():
    print("Creating WMS Demo Data...")

    # ── Warehouse Zones ──────────────────────────────────────────────
    zones = [
        {"zone_code": "Z-RECV", "zone_name": "Receiving Bay",      "zone_type": "Receiving",  "temperature_zone": "Ambient",  "max_capacity_kg": 5000, "priority": 1, "is_active": 1},
        {"zone_code": "Z-BULK", "zone_name": "Bulk Storage",       "zone_type": "Storage",    "temperature_zone": "Ambient",  "max_capacity_kg": 20000,"priority": 2, "is_active": 1},
        {"zone_code": "Z-PICK", "zone_name": "Picking Zone",       "zone_type": "Picking",    "temperature_zone": "Ambient",  "max_capacity_kg": 8000, "priority": 3, "is_active": 1},
        {"zone_code": "Z-COLD", "zone_name": "Cold Storage",       "zone_type": "Storage",    "temperature_zone": "Cold",     "max_capacity_kg": 3000, "priority": 4, "is_active": 1},
        {"zone_code": "Z-DISP", "zone_name": "Dispatch Staging",   "zone_type": "Dispatch",   "temperature_zone": "Ambient",  "max_capacity_kg": 4000, "priority": 5, "is_active": 1},
    ]

    zone_names = []
    for z in zones:
        if not frappe.db.exists("Warehouse Zone", {"zone_code": z["zone_code"]}):
            doc = frappe.new_doc("Warehouse Zone")
            doc.update(z)
            doc.insert(ignore_permissions=True)
            zone_names.append(doc.name)
            print(f"  Created Zone: {doc.zone_name}")
        else:
            zone_names.append(frappe.db.get_value("Warehouse Zone", {"zone_code": z["zone_code"]}, "name"))

    # ── Inbound Shipments ────────────────────────────────────────────
    inbound_shipments = [
        {
            "posting_date": today(),
            "status": "Received",
            "vehicle_number": "TN-01-AB-1234",
            "expected_arrival": now_datetime(),
            "actual_arrival": now_datetime(),
            "putaway_strategy": "FIFO",
            "qc_required": 1,
        },
        {
            "posting_date": add_days(today(), -1),
            "status": "Putaway Done",
            "vehicle_number": "MH-02-CD-5678",
            "expected_arrival": add_days(today(), -1) + " 09:00:00",
            "actual_arrival": add_days(today(), -1) + " 09:30:00",
            "putaway_strategy": "FEFO",
            "qc_required": 0,
        },
        {
            "posting_date": add_days(today(), -2),
            "status": "In Transit",
            "vehicle_number": "KA-03-EF-9012",
            "expected_arrival": today() + " 14:00:00",
            "putaway_strategy": "Zone Based",
            "qc_required": 1,
        },
    ]

    for s in inbound_shipments:
        doc = frappe.new_doc("Inbound Shipment")
        doc.update(s)
        doc.insert(ignore_permissions=True)
        print(f"  Created Inbound Shipment: {doc.name}")

    # ── Outbound Shipments ───────────────────────────────────────────
    outbound_shipments = [
        {
            "posting_date": today(),
            "status": "Packed",
            "channel": "B2C",
            "tracking_number": "AWB-2026-001",
            "total_packages": 3,
            "gross_weight_kg": 12.5,
        },
        {
            "posting_date": today(),
            "status": "Dispatched",
            "channel": "B2B",
            "tracking_number": "AWB-2026-002",
            "total_packages": 10,
            "gross_weight_kg": 45.0,
        },
        {
            "posting_date": add_days(today(), -1),
            "status": "Delivered",
            "channel": "B2C",
            "tracking_number": "AWB-2026-003",
            "total_packages": 1,
            "gross_weight_kg": 2.3,
        },
        {
            "posting_date": today(),
            "status": "Pick Pending",
            "channel": "B2C",
            "tracking_number": "",
            "total_packages": 0,
            "gross_weight_kg": 0,
        },
    ]

    for s in outbound_shipments:
        doc = frappe.new_doc("Outbound Shipment")
        doc.update(s)
        doc.insert(ignore_permissions=True)
        print(f"  Created Outbound Shipment: {doc.name}")

    # ── Pick Lists ───────────────────────────────────────────────────
    pick_lists = [
        {
            "pick_type": "Single Order",
            "posting_date": today(),
            "status": "Open",
            "priority": "High",
            "total_lines": 5,
            "picked_lines": 0,
            "short_lines": 0,
        },
        {
            "pick_type": "Batch Pick",
            "posting_date": today(),
            "status": "In Progress",
            "priority": "Medium",
            "total_lines": 12,
            "picked_lines": 8,
            "short_lines": 1,
        },
        {
            "pick_type": "Zone Pick",
            "posting_date": add_days(today(), -1),
            "status": "Completed",
            "priority": "Low",
            "total_lines": 8,
            "picked_lines": 8,
            "short_lines": 0,
        },
    ]

    for p in pick_lists:
        doc = frappe.new_doc("Pick List WMS")
        doc.update(p)
        doc.insert(ignore_permissions=True)
        print(f"  Created Pick List: {doc.name}")

    # ── Delivery Runs ────────────────────────────────────────────────
    delivery_runs = [
        {
            "run_date": today(),
            "vehicle": "VAN-001",
            "status": "Out for Delivery",
            "departure_time": today() + " 08:00:00",
            "total_shipments": 15,
            "delivered_count": 8,
            "failed_count": 0,
        },
        {
            "run_date": today(),
            "vehicle": "BIKE-003",
            "status": "Out for Delivery",
            "departure_time": today() + " 09:30:00",
            "total_shipments": 25,
            "delivered_count": 20,
            "failed_count": 2,
        },
        {
            "run_date": add_days(today(), -1),
            "vehicle": "VAN-002",
            "status": "Completed",
            "departure_time": add_days(today(), -1) + " 08:00:00",
            "return_time": add_days(today(), -1) + " 17:30:00",
            "total_shipments": 18,
            "delivered_count": 17,
            "failed_count": 1,
        },
    ]

    for r in delivery_runs:
        doc = frappe.new_doc("Delivery Run")
        doc.update(r)
        doc.insert(ignore_permissions=True)
        print(f"  Created Delivery Run: {doc.name}")

    # ── Cycle Count Entries ──────────────────────────────────────────
    cycle_counts = [
        {
            "posting_date": today(),
            "count_type": "Full Count",
            "status": "In Progress",
            "total_lines": 20,
            "variance_lines": 2,
            "variance_value": 1500.00,
        },
        {
            "posting_date": add_days(today(), -3),
            "count_type": "Spot Check",
            "status": "Completed",
            "total_lines": 5,
            "variance_lines": 0,
            "variance_value": 0,
        },
        {
            "posting_date": add_days(today(), -7),
            "count_type": "ABC Count",
            "status": "Completed",
            "total_lines": 30,
            "variance_lines": 4,
            "variance_value": 3200.00,
        },
    ]

    for c in cycle_counts:
        doc = frappe.new_doc("Cycle Count Entry")
        doc.update(c)
        doc.insert(ignore_permissions=True)
        print(f"  Created Cycle Count: {doc.name}")

    # ── Batch Expiry Alerts ──────────────────────────────────────────
    batch_alerts = [
        {
            "expiry_date": add_days(today(), 7),
            "days_to_expiry": 7,
            "available_qty": 50.0,
            "alert_level": "Critical",
            "action_taken": "Marked for Clearance",
            "remarks": "Urgent clearance required",
        },
        {
            "expiry_date": add_days(today(), 30),
            "days_to_expiry": 30,
            "available_qty": 120.0,
            "alert_level": "Warning",
            "action_taken": "Under Review",
            "remarks": "Monitor stock movement",
        },
        {
            "expiry_date": add_days(today(), 90),
            "days_to_expiry": 90,
            "available_qty": 200.0,
            "alert_level": "Info",
            "action_taken": "No Action",
            "remarks": "Normal stock rotation",
        },
    ]

    for b in batch_alerts:
        doc = frappe.new_doc("Batch Expiry Alert")
        doc.update(b)
        doc.insert(ignore_permissions=True)
        print(f"  Created Batch Expiry Alert: {doc.name}")

    frappe.db.commit()
    print("\n✅ WMS Demo Data created successfully!")

create_demo_data()
