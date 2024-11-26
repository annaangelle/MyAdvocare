describe('Profile Update End-to-End Test', () => {
  it('Logs in, updates a profile, and logs out', () => {
    // Step 1: Visit the login page
    cy.visit('/login');

    // Step 2: Log in
    cy.get('input[name="username"]').type('maddia0110@gmail.com'); // Using mine to test
    cy.get('input[name="password"]').type('OctoberFirst01!!');
    cy.get('button[type="submit"]').click();

    // Step 3: Verify login success
    cy.url().should('include', '/user/list/');

    // Step 4: Navigate to profile details
    cy.get('a[href="/user/1/"]').click();

    // Step 5: Update the profile
    cy.get('a[href="/user/1/profile/list/"]').click();
    cy.get('a[href="/user/1/profile/21/"]').click();
    cy.get('a[href="/user/1/profile/update/21/"]').click();
    cy.get('input[name="profile_name"]').clear().type('Updated Profile');
    cy.get('button[type="submit"].btn-primary').click();

    // Step 6: Verify profile update
    cy.contains('Updated Profile').should('exist');
    cy.get('a[href="/user/1/profile/list/"]').click();

    // Step 7: Open dropdown menu to logout
    cy.get('a.nav-link.dropdown-toggle').click();

    // Step 8: Click "Log out"
    cy.get('button[type="submit"]').click();

    // Step 9: Verify logout
    cy.url().should('include', '/accounts/logout/');
  });
});
