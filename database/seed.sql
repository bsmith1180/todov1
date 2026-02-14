-- Seed Data for Todo App
-- Sample data for development and testing

-- Insert test users
-- Note: These are test passwords hashed with bcrypt
-- Password for both users: "password123"
INSERT INTO users (email, password_hash) VALUES
    ('alice@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYfHrKwdD5K'),
    ('bob@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYfHrKwdD5K');

-- Insert sample todos for Alice (user_id = 1)
INSERT INTO todos (user_id, title, description, completed, priority, due_date) VALUES
    (1, 'Complete project proposal', 'Draft and submit the Q1 project proposal to management', 0, 3, datetime('now', '+2 days')),
    (1, 'Review pull requests', 'Review and merge pending PRs from the team', 0, 2, datetime('now', '+1 day')),
    (1, 'Update documentation', 'Add API documentation for new endpoints', 0, 1, datetime('now', '+5 days')),
    (1, 'Buy groceries', 'Milk, eggs, bread, vegetables', 1, 1, datetime('now', '-1 day')),
    (1, 'Schedule team meeting', 'Set up weekly sync with the development team', 0, 2, datetime('now', '+3 days'));

-- Insert sample todos for Bob (user_id = 2)
INSERT INTO todos (user_id, title, description, completed, priority, due_date) VALUES
    (2, 'Fix authentication bug', 'Users cannot log in with special characters in password', 0, 3, datetime('now', '+1 day')),
    (2, 'Write unit tests', 'Add tests for the new user registration flow', 0, 2, datetime('now', '+4 days')),
    (2, 'Read React documentation', 'Learn about new React 19 features', 0, 0, NULL),
    (2, 'Call dentist', 'Schedule annual checkup', 1, 1, datetime('now', '-2 days'));

-- Priority levels:
-- 0 = Low
-- 1 = Normal
-- 2 = High
-- 3 = Urgent
