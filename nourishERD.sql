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
                                    "total_household_size" INT,
                                    PRIMARY KEY ("enrollment_ID"),
                                    CONSTRAINT "FK_AnnualEnrollment_enrollment_year"
                                        FOREIGN KEY ("enrollment_year")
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
                               PRIMARY KEY ("staff_id")
);

CREATE TABLE "InventoryItem" (
                                 "item_id" INT,
                                 "distributor_id" INT,
                                 "item_name" TEXT,
                                 "pounds" REAL,
                                 PRIMARY KEY ("item_id", "distributor_id")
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
                                  "hours_worked" REAL,
                                  PRIMARY KEY ("shift_ID"),
                                  CONSTRAINT "FK_VolunteerShift_shift_ID"
                                      FOREIGN KEY ("shift_ID")
                                          REFERENCES "Volunteer "("volunteer_ID")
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
                         PRIMARY KEY ("visit_ID")
);

CREATE TABLE "DistributorDonation" (
                                       "distributor_ID" INT,
                                       "donation_id" INT,
                                       "date_received" DATE,
                                       "pounds_recieved" REAL,
                                       PRIMARY KEY ("distributor_ID", "donation_id")
);

