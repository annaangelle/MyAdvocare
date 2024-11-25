describe('Medication Create and Update Test', () => {
    it('Should log in and create and update a medication', () => {
      // Visit login page and log in
      cy.visit('http://127.0.0.1:8000/login/');
      cy.get('input[name="username"]').type('annaangelle03@gmail.com');
      cy.get('input[name="password"]').type('Tla42175');
      cy.get('button[type="submit"]').click();

      cy.contains('Anna Angelle').should('be.visible');

      // Navigate to profile selection and then to the dashboard
      cy.contains('Anna Angelle').click();

      cy.contains('View Profile List').click();
      cy.contains('Anna').click();
      cy.visit('/user/1/profile/1/dashboard');
      cy.get('input[name="username"]').type('annaangelle03@gmail.com');
      cy.get('input[name="password"]').type('Tla42175');
      cy.get('button[type="submit"]').click();
      //cy.contains('Dashboard').click();
      //cy.url().should('include', '/user/1/profile/1/dashboard');

      // Navigate to medication tracker
      cy.contains('Medication Tracker').click();
      cy.contains('Add Medication').click();

      // Create a new medication
      cy.get('input[name="name"]').type('XYZ');
      cy.get('input[name="dosage"]').type('200mg');
      cy.get('input[name="date_taken"]').type('2024-11-23');
      cy.get('input[name="time_taken"]').type('10:30:32');

      // Select the profile from the dropdown
      cy.get('select[name="profile"]').select('annaangelle03@gmail.com - Anna');

      // Submit the medication form
      cy.get('button[type="submit"]').click();





        // Navigate to medication tracker

        // Select a medication to update
        cy.contains('Edit').click();
        cy.get('input[name="dosage"]').clear().type('400mg');
        cy.get('button[type="submit"]').click();

        // Verify the medication was updated
        cy.contains('400mg');

        // Log out
        //cy.visit('/accounts/logout/');
        cy.visit('/user/1/');
      //cy.contains('annaangelle03@gmail.com').click();
      //cy.visit('http://127.0.0.1:8000/login/');
      //cy.get('input[name="username"]').type('annaangelle03@gmail.com');
      //cy.get('input[name="password"]').type('Tla42175');
      //cy.get('button[type="submit"]').click();
        cy.contains('annaangelle03@gmail.com').click();

        cy.contains('Log out').click();
    });
  });
