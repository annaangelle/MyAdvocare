describe('Login, navigate through user/profile lists, manage medications, and logout', () => {
  it('logs in, manages medications (add, edit, view, delete), and logs out', () => {
    // Visit the login page
    cy.visit('/accounts/login/');

    // Fill out login form and submit
    cy.get('input[name="username"]').type('testuser123@gmail.com'); // Replace with a valid username
    cy.get('input[name="password"]').type('Underscore78'); // Replace with a valid password
    cy.get('form').submit();

    // Ensure the user is redirected to the user list
    cy.url().should('include', '/user/list/');

    // Select the third user (e.g., "test user") from the user list
    cy.get('a').contains('test user').click();

    // Ensure the user detail page is loaded
    cy.url().should('include', '/user/3/');

    // Click "View Profile List" on the user detail page
    cy.get('a').contains('View Profile List').click();

    // Ensure the profile list is loaded
    cy.url().should('include', '/user/3/profile/list/');

    cy.get('a').contains('testuser0').click();

    cy.visit('/user/3/profile/5/dashboard/');

    // Ensure the dashboard page is loaded
    cy.url().should('include', '/user/3/profile/5/dashboard/');

    // Navigate to the medication section (assuming a similar structure as the symptom tracker)
    cy.get('a').contains('Medication Tracker').click();

    // Ensure the medication tracker page is loaded
    cy.url().should('include', '/user/3/profile/5/dashboard/medications/');

    // Add a new medication
    cy.get('a').contains('Add Medication').click();
    cy.get('select[name="profile"]').select('testuser123@gmail.com - testuser0'); // Select a profile
    cy.get('input[name="name"]').type('Aspirin'); // Medication name
    cy.get('input[name="dosage"]').type('500mg'); // Dosage
    cy.get('input[name="date_taken"]').type('2024-11-24'); // Date taken
    cy.get('input[name="time_taken"]').type('08:00'); // Time taken
    cy.get('form').submit();

    // Ensure the user is redirected back to the medication list page
    cy.url().should('include', '/user/3/profile/5/dashboard/medications/');
    cy.contains('Aspirin').should('exist');
    cy.get('a').contains('View').click(); // View the added medication

    // Edit the medication
    cy.get('a').contains('Update').click(); // Click the "Edit" button
    cy.get('input[name="dosage"]').clear().type('250mg'); // Update dosage
    cy.get('form').submit(); // Submit the form

    // View the updated medication detail
    cy.url().should('include', '/user/3/profile/5/dashboard/medications/'); // Ensure it returns to the medication list
    cy.contains('Aspirin').should('exist'); // Click the medication again
    cy.contains('250mg').should('exist'); // Verify updated dosage

    // Delete the medication
    cy.get('a').contains('Delete').click(); // Click the "Delete" button
    cy.get('button').contains('Confirm').click(); // Confirm the deletion (if a confirmation dialog exists)

    // Ensure the medication is no longer visible
    cy.url().should('include', '/user/3/profile/5/dashboard/medications/'); // Back to the medication list
    cy.contains('Aspirin').should('not.exist'); // Verify it is deleted

    cy.visit('/user/3/profile/5/');

    // Log out by clicking the email in the corner and selecting "Logout"
    cy.get('a').contains('testuser123@gmail.com').click();
    cy.get('button').contains('Log out').click();
    // Ensure the user is logged out and redirected to the login page
    cy.url().should('include', '/accounts/logout/');
  });
});
