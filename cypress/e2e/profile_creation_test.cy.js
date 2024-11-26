describe('Profile Creation End-to-End Test', () => {
  it('Logs in, creates a profile, and logs out', () => {
    // Step 1: Visit the login page
    cy.visit('/login/');

    // Step 2: Log in
    cy.get('input[name="username"]').type('maddia0110@gmail.com'); // Using mine to test
    cy.get('input[name="password"]').type('OctoberFirst01!!');
    cy.get('button[type="submit"]').click();

    // Step 3: Verify login success
    cy.url().should('include', '/user/list/');

    // Step 4: Navigate to create profile
    cy.get('a[href="/user/1/"]').click();

    // Step 5: Fill out profile creation form
    cy.get('a[href="/user/1/profile/create/"]').click();
    cy.get('input[name="profile_name"]').type('New Profile');
    cy.get('button[type="submit"].btn-primary').click();

    // Step 6: Verify profile creation
    cy.contains('New Profile').should('exist');

    // Step 7: Open dropdown menu to logout
    cy.get('a.nav-link.dropdown-toggle').click();

    // Step 8: Click "Log out"
    cy.get('button[type="submit"]').click();

    // Step 9: Verify logout
    cy.url().should('include', '/accounts/logout/');
  });
});
