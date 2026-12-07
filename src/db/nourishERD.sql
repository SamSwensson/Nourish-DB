CREATE TABLE "Family" (
    "family_id" INT,
    "stored_sign_in" TEXT,
    PRIMARY KEY ("family_id")
);

CREATE TABLE "AnnualEnrollment" (
    "enrollment_ID" INT,
    "family_id" INT,
    "enrollment_year" INT,
    "name" TEXT,
    "proxy_list" TEXT,
    "number_of_children" INT,
    "number_of_adults" INT,
    "number_of_seniors" INT,
    "household_size" INT,
    PRIMARY KEY ("enrollment_ID"),
    CONSTRAINT "FK_AnnualEnrollment_family_id"
        FOREIGN KEY ("family_id")
            REFERENCES "Family"("family_id")
);

CREATE TABLE "Distributor" (
    "distributor_ID" INT,
    "distributor_name" TEXT,
    PRIMARY KEY ("distributor_ID")
);

CREATE TABLE "PermanentStaff" (
    "staff_id" INT,
    "position" TEXT,
    "first_name" TEXT,
    "last_name" TEXT,
    "email" TEXT,
    PRIMARY KEY ("staff_id")
);

CREATE TABLE "SystemLogin" (
    "staff_id" INT,
    "username" TEXT,
    "password_hash" TEXT,
    "hash_method" CHAR,
    PRIMARY KEY ("staff_id"),
    CONSTRAINT "FK_SystemLogin_staff_id"
        FOREIGN KEY ("staff_id")
            REFERENCES "PermanentStaff"("staff_id")
);

CREATE TABLE "InventoryItem" (
    "item_id" INT,
    "distributor_id" INT,
    "item_name" TEXT,
    "pounds" REAL,
    PRIMARY KEY ("item_id", "distributor_id"),
    CONSTRAINT "FK_InventoryItem_distributor_id"
        FOREIGN KEY ("distributor_id")
            REFERENCES "Distributor"("distributor_ID")
);

CREATE TABLE "Volunteer" (
    "volunteer_ID" INT,
    "first_name" TEXT,
    "last_name" TEXT,
    "cumulative_hours" REAL,
    PRIMARY KEY ("volunteer_ID")
);

CREATE TABLE "VolunteerShift" (
    "shift_ID" INT,
    "volunteer_ID" INT,
    "start_time" TIME,
    "end_time" TIME,
    PRIMARY KEY ("shift_ID"),
    CONSTRAINT "FK_VolunteerShift_volunteer_ID"
        FOREIGN KEY ("volunteer_ID")
            REFERENCES "Volunteer"("volunteer_ID")
);

CREATE TABLE "Visit" (
    "visit_ID" INT,
    "family_id" INT,
    "visit_date" DATE,
    "name" TEXT,
    "number_of_children" INT,
    "number_of_adults" INT,
    "number_of_seniors" INT,
    "household_size" INT,
    "pounds_per_household" INT,
    PRIMARY KEY ("visit_ID"),
    CONSTRAINT "FK_Visit_family_id"
        FOREIGN KEY ("family_id")
            REFERENCES "Family"("family_id")
);

CREATE TABLE "DistributorDonation" (
    "distributor_ID" INT,
    "donation_id" INT,
    "date_received" DATE,
    "pounds_recieved" REAL,
    PRIMARY KEY ("distributor_ID", "donation_id"),
    CONSTRAINT "FK_DistributorDonation_distributor_ID"
        FOREIGN KEY ("distributor_ID")
            REFERENCES "Distributor"("distributor_ID")
);
