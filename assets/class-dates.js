// Hides public class dates once admission closes: 9:15 AM Eastern on class day.
// Used by class-schedule.html and payments.html. Mark each date with data-day="YYYY-MM-DD".
(function () {
  var parts = {};
  new Intl.DateTimeFormat('en-US', {
    timeZone: 'America/New_York', hourCycle: 'h23',
    year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit'
  }).formatToParts(new Date()).forEach(function (p) { parts[p.type] = p.value; });
  var now = parts.year + '-' + parts.month + '-' + parts.day + 'T' + parts.hour + ':' + parts.minute;
  var dates = document.querySelectorAll('[data-day]');
  if (!dates.length) return;
  var list = dates[0].parentNode;
  dates.forEach(function (el) { if (el.dataset.day + 'T09:15' <= now) el.remove(); });
  if (!list.querySelector('[data-day]')) {
    var p = document.createElement('p');
    p.innerHTML = 'New class dates are being scheduled. Call <a href="tel:+19292440744">929-244-0744</a> for the next date.';
    list.appendChild(p);
  }
})();
