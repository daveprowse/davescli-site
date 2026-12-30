<form class="pt-contact" action="https://api.web3forms.com/submit" method="POST">
  <input type="hidden" name="access_key" value="767d1ac3-5b68-4358-aaa8-96f2c3305965">
  <input type="hidden" name="from_name" value="Dave's CLI">
  <input type="hidden" name="subject" value="Message from davescli.com">
  <input type="hidden" name="redirect" value="https://davescli.com/message-sent/">
  <input type="checkbox" name="botcheck" class="pt-contact__trap" tabindex="-1" autocomplete="off" aria-hidden="true">
  <label for="contact-name">Name</label>
  <input id="contact-name" type="text" name="name" autocomplete="name" maxlength="100" required>
  <label for="contact-email">Email</label>
  <input id="contact-email" type="email" name="email" autocomplete="email" maxlength="200" required>
  <label for="contact-message">Message</label>
  <textarea id="contact-message" name="message" rows="7" maxlength="5000" required></textarea>
  <button type="submit" class="md-button md-button--primary">Send message</button>
</form>
