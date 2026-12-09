```sql
-- =========================================================
--  Enterprise Restaurant Management System (ERMS) Schema
-- =========================================================

-- Create schema
CREATE SCHEMA IF NOT EXISTS erms;
SET search_path TO erms;

-- ---------------------------------------------------------
--  1. Locations (multi‑location support)
-- ---------------------------------------------------------
CREATE TABLE locations (
    location_id          BIGSERIAL PRIMARY KEY,
    name                 VARCHAR(100) NOT NULL,
    address              VARCHAR(255) NOT NULL,
    timezone             VARCHAR(50)  NOT NULL,
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- ---------------------------------------------------------
--  2. Tables (physical tables in a location)
-- ---------------------------------------------------------
CREATE TABLE tables (
    table_id             BIGSERIAL PRIMARY KEY,
    location_id          BIGINT NOT NULL REFERENCES locations(location_id) ON DELETE CASCADE,
    table_number         VARCHAR(10) NOT NULL,
    capacity             INT NOT NULL CHECK (capacity > 0),
    status               VARCHAR(20) NOT NULL DEFAULT 'available',  -- available, occupied, reserved, out_of_service
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE UNIQUE INDEX uq_tables_location_number ON tables(location_id, table_number);

-- ---------------------------------------------------------
--  3. Guests & Loyalty
-- ---------------------------------------------------------
CREATE TABLE guests (
    guest_id             BIGSERIAL PRIMARY KEY,
    first_name           VARCHAR(50) NOT NULL,
    last_name            VARCHAR(50) NOT NULL,
    email                VARCHAR(100) UNIQUE,
    phone                VARCHAR(20),
    loyalty_id           BIGINT REFERENCES loyalty_program(loyalty_id) ON DELETE SET NULL,
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE TABLE loyalty_program (
    loyalty_id           BIGSERIAL PRIMARY KEY,
    points               BIGINT NOT NULL DEFAULT 0,
    tier                 VARCHAR(20) NOT NULL DEFAULT 'Bronze',
    last_updated         TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- ---------------------------------------------------------
--  4. Reservations
-- ---------------------------------------------------------
CREATE TABLE reservations (
    reservation_id       BIGSERIAL PRIMARY KEY,
    guest_id             BIGINT NOT NULL REFERENCES guests(guest_id) ON DELETE CASCADE,
    location_id          BIGINT NOT NULL REFERENCES locations(location_id) ON DELETE CASCADE,
    table_id             BIGINT REFERENCES tables(table_id) ON DELETE SET NULL,
    reservation_time     TIMESTAMP WITH TIME ZONE NOT NULL,
    party_size           INT NOT NULL CHECK (party_size > 0),
    status               VARCHAR(20) NOT NULL DEFAULT 'pending',   -- pending, confirmed, cancelled, completed
    special_requests     TEXT,
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX idx_reservations_guest ON reservations(guest_id);
CREATE INDEX idx_reservations_location ON reservations(location_id);

-- ---------------------------------------------------------
--  5. Menu & Modifiers
-- ---------------------------------------------------------
CREATE TABLE menu_categories (
    category_id          BIGSERIAL PRIMARY KEY,
    name                 VARCHAR(50) NOT NULL,
    description          TEXT,
    position             INT NOT NULL DEFAULT 0
);

CREATE TABLE menu_items (
    item_id              BIGSERIAL PRIMARY KEY,
    category_id          BIGINT NOT NULL REFERENCES menu_categories(category_id) ON DELETE CASCADE,
    name                 VARCHAR(100) NOT NULL,
    description          TEXT,
    base_price           NUMERIC(10,2) NOT NULL CHECK (base_price >= 0),
    is_available         BOOLEAN NOT NULL DEFAULT TRUE,
    is_vegan             BOOLEAN NOT NULL DEFAULT FALSE,
    is_gluten_free       BOOLEAN NOT NULL DEFAULT FALSE,
    nutrition_info       JSONB,
    position             INT NOT NULL DEFAULT 0
);
CREATE INDEX idx_menu_items_category ON menu_items(category_id);

CREATE TABLE modifiers (
    modifier_id          BIGSERIAL PRIMARY KEY,
    name                 VARCHAR(100) NOT NULL,
    price_adjustment     NUMERIC(10,2) NOT NULL DEFAULT 0.00,
    is_required          BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE item_modifiers (
    item_id              BIGINT NOT NULL REFERENCES menu_items(item_id) ON DELETE CASCADE,
    modifier_id          BIGINT NOT NULL REFERENCES modifiers(modifier_id) ON DELETE CASCADE,
    PRIMARY KEY (item_id, modifier_id)
);

-- ---------------------------------------------------------
--  6. Orders & Order Items
-- ---------------------------------------------------------
CREATE TABLE orders (
    order_id             BIGSERIAL PRIMARY KEY,
    reservation_id       BIGINT REFERENCES reservations(reservation_id) ON DELETE SET NULL,
    table_id             BIGINT REFERENCES tables(table_id) ON DELETE SET NULL,
    server_id            BIGINT REFERENCES staff(staff_id) ON DELETE SET NULL,
    status               VARCHAR(20) NOT NULL DEFAULT 'pending',   -- pending, in_progress, completed, cancelled
    total_amount         NUMERIC(10,2) NOT NULL DEFAULT 0.00,
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX idx_orders_reservation ON orders(reservation_id);
CREATE INDEX idx_orders_server ON orders(server_id);

CREATE TABLE order_items (
    order_item_id        BIGSERIAL PRIMARY KEY,
    order_id             BIGINT NOT NULL REFERENCES orders(order_id) ON DELETE CASCADE,
    menu_item_id         BIGINT NOT NULL REFERENCES menu_items(item_id) ON DELETE RESTRICT,
    quantity             INT NOT NULL CHECK (quantity > 0),
    price_at_time        NUMERIC(10,2) NOT NULL,
    status               VARCHAR(20) NOT NULL DEFAULT 'pending',   -- pending, prepared, served, cancelled
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX idx_order_items_order ON order_items(order_id);

-- ---------------------------------------------------------
--  7. Kitchen Display System (KDS)
-- ---------------------------------------------------------
CREATE TABLE kitchen_orders (
    kitchen_order_id     BIGSERIAL PRIMARY KEY,
    order_id             BIGINT NOT NULL REFERENCES orders(order_id) ON DELETE CASCADE,
    status               VARCHAR(20) NOT NULL DEFAULT 'queued',  -- queued, in_progress, completed, cancelled
    assigned_staff_id    BIGINT REFERENCES staff(staff_id) ON DELETE SET NULL,
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX idx_kitchen_orders_order ON kitchen_orders(order_id);

-- ---------------------------------------------------------
--  8. Inventory & Procurement
-- ---------------------------------------------------------
CREATE TABLE inventory_items (
    inventory_item_id    BIGSERIAL PRIMARY KEY,
    name                 VARCHAR(100) NOT NULL,
    unit                 VARCHAR(20) NOT NULL,      -- e.g., kg, L, pieces
    location_id          BIGINT NOT NULL REFERENCES locations(location_id) ON DELETE CASCADE,
    quantity_on_hand     NUMERIC(12,4) NOT NULL DEFAULT 0.0000,
    reorder_threshold    NUMERIC(12,4) NOT NULL DEFAULT 0.0000,
    reorder_quantity     NUMERIC(12,4) NOT NULL DEFAULT 0.0000,
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX idx_inventory_items_location ON inventory_items(location_id);

CREATE TABLE inventory