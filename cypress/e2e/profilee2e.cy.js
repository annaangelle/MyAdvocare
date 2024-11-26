describe('Profile end to end test', () => {
    it('Let user create profile', () => {
        //LOGIN first
        cy.visit('/login');
        cy.get('form')
        cy.get('input[name="username"]').type('abigail.bourgeois@yahoo.com');
        cy.get('input[name="password"]').type('1234')
        cy.get('form').submit();

        //brought to user list
        cy.contains('Abigail Bourgeois').click();
        cy.contains('abbybee')
        //go to Create Profile
        cy.contains('Create a Profile').click();
        cy.get('input[name="profile_name"]').clear().type('abbyb');
        cy.contains('button', 'Create').click();
        //check if re-directed to profile list
        cy.contains('Profile List');
        //logout
        cy.contains('abigail.bourgeois@yahoo.com').click();
        cy.contains('Log out').click()

    });
});
