describe('Login, navigate through user/profile lists, manage symptoms, and logout', () => {
  it('logs in, manages symptoms (add, edit, view, delete), and logs out', () => {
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

    // Navigate to the symptom tracker section
    cy.get('a').contains('Symptom Tracker').click();

    // Ensure the symptom tracker page is loaded
    cy.url().should('include', '/user/3/profile/5/dashboard/symptoms/');

    // Add a new symptom
    cy.get('a').contains('Add New Symptom').click();
    cy.get('select[name="profile"]').select('testuser123@gmail.com - testuser0'); // Select a profile
    cy.get('select[name="symptom_type"]').select('headache'); // Select a symptom type
    cy.get('select[name="symptom_severity"]').select('moderate'); // Select severity
    cy.get('textarea[name="notes"]').type('Severe headache for 2 days'); // Add notes
    cy.get('form').submit();

    // Ensure the user is redirected back to the symptom list page
    cy.url().should('include', '/user/3/profile/5/dashboard/symptoms/');
    cy.get('a').contains('headache').click();

    // Edit the symptom
    cy.get('a').contains('Edit').click(); // Click the "Edit" button
    cy.get('textarea[name="notes"]').clear().type('Mild headache for 1 day'); // Update notes
    cy.get('form').submit(); // Submit the form

    // View the updated symptom detail
    cy.url().should('include', '/user/3/profile/5/dashboard/symptoms/'); // Ensure it returns to the symptom list
    cy.get('a').contains('headache').click(); // Click the symptom again
    cy.contains('Mild headache for 1 day').should('exist'); // Verify updated notes

    // Delete the symptom
    cy.get('a').contains('Delete').click(); // Click the "Delete" button
    cy.get('button').contains('Confirm').click(); // Confirm the deletion (if a confirmation dialog exists)

    // Ensure the symptom is no longer visible
    cy.url().should('include', '/user/3/profile/5/dashboard/symptoms/'); // Back to the symptom list
    cy.contains('headache').should('not.exist'); // Verify it is deleted

    // Log out by clicking the email in the corner and selecting "Logout"
    cy.get('a').contains('testuser123@gmail.com').click();
    cy.get('button').contains('Log out').click();
    // Ensure the user is logged out and redirected to the login page
    cy.url().should('include', '/accounts/logout/');
  });
});
