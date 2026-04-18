select * from todo

insert into todo (title, description, priority, completed, owner_id)
values ('Buy groceries', 'Get milk, eggs, bread, and vegetables from the store', 2, 0, 1),
       ('Finish project report', 'Complete the quarterly report and submit to manager', 1, 0, 1),
       ('Schedule dentist appointment', 'Call dentist office to book cleaning appointment', 3, 0, 1),
       ('Review pull requests', 'Review and approve pending PRs in the repository', 2, 0, 2),
       ('Prepare presentation', 'Create slides for next week team meeting', 1, 0, 2),
       ('Update documentation', 'Add API documentation for new endpoints', 3, 0, 2)