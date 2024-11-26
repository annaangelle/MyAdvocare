describe('User end to end test', () => {
    it('Let user update their information', () => {
        //LOGIN first
        cy.visit('/login');
        cy.get('form')
        cy.get('input[name="username"]').type('abigail.bourgeois@yahoo.com');
        cy.get('input[name="password"]').type('1234')
        cy.get('form').submit();

        //brought to user list
        cy.contains('Abigail Bourgeois').click();
        cy.contains('abbybee')
        //go to user update
        cy.contains('Update').click();
        cy.get('input[name="username"]').clear().type('abbybee123');
        cy.contains('Save').click();
        //check if re-directed to user list
        cy.contains('User List');
        //logout
        cy.contains('abigail.bourgeois@yahoo.com').click();
        cy.contains('Log out').click()

    });
});
