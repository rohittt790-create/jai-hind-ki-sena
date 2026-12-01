// Interactive Defence Eligibility Calculator

document.addEventListener('DOMContentLoaded', function () {
  const form = document.getElementById('eligibilityForm');
  const resultsContainer = document.getElementById('eligibilityResults');
  const emptyState = document.getElementById('emptyState');
  const entriesList = document.getElementById('entriesList');
  const countBadge = document.getElementById('matchCountBadge');

  if (!form) return;

  form.addEventListener('submit', function (e) {
    e.preventDefault();

    const age = parseFloat(document.getElementById('inputAge').value);
    const gender = document.getElementById('inputGender').value;
    const education = document.getElementById('inputEducation').value;
    const percentage = parseFloat(document.getElementById('inputPercentage').value || 60);

    const submitBtn = form.querySelector('button[type="submit"]');
    const originalBtnText = submitBtn.innerHTML;
    submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Evaluating Criteria...';
    submitBtn.disabled = true;

    fetch('/api/check-eligibility', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        age: age,
        gender: gender,
        education: education,
        percentage: percentage
      })
    })
    .then(response => response.json())
    .then(data => {
      submitBtn.innerHTML = originalBtnText;
      submitBtn.disabled = false;

      resultsContainer.classList.remove('d-none');
      if (emptyState) emptyState.classList.add('d-none');

      countBadge.textContent = `${data.count} Eligible Entries Found`;

      if (data.count === 0) {
        entriesList.innerHTML = `
          <div class="col-12 text-center py-4">
            <div class="p-4 rounded-3" style="background: rgba(230, 81, 0, 0.1); border: 1px dashed var(--saffron);">
              <i class="fas fa-exclamation-triangle fa-2x text-warning mb-2"></i>
              <h5>No Immediate Direct Entries Found</h5>
              <p class="text-muted mb-0">Based on age ${age} and selected qualification, direct officer criteria were not met. Check Territorial Army or Agnipath rally guidelines.</p>
            </div>
          </div>
        `;
        return;
      }

      let html = '';
      data.entries.forEach(entry => {
        let badgeClass = 'badge-army';
        let branchIcon = 'fa-shield-halved';

        if (entry.branch.includes('Navy')) {
          badgeClass = 'badge-navy';
          branchIcon = 'fa-anchor';
        } else if (entry.branch.includes('Air Force')) {
          badgeClass = 'badge-airforce';
          branchIcon = 'fa-jet-fighter';
        } else if (entry.branch.includes('Tri-Services')) {
          badgeClass = 'badge-saffron';
          branchIcon = 'fa-award';
        }

        html += `
          <div class="col-md-6 mb-3">
            <div class="card-tactical h-100 p-3">
              <div class="d-flex justify-content-between align-items-start mb-2">
                <span class="${badgeClass}"><i class="fas ${branchIcon} me-1"></i> ${entry.branch}</span>
                <span class="badge bg-dark border border-secondary text-light">${entry.type}</span>
              </div>
              <h5 class="fw-bold mb-1" style="color: #FFFFFF;">${entry.name}</h5>
              <p class="text-muted small mb-2">${entry.description}</p>
              <div class="p-2 mb-3 rounded" style="background: rgba(10, 19, 12, 0.7); font-size: 0.85rem; border-left: 3px solid var(--saffron);">
                <span class="text-warning fw-semibold">Selection Process:</span> ${entry.exam}
              </div>
              <div class="mt-auto pt-2 border-top border-secondary">
                <a href="${entry.link}" target="_blank" rel="noopener noreferrer" class="btn btn-sm btn-army-outline w-100">
                  <i class="fas fa-external-link-alt me-1"></i> Official Portal Link
                </a>
              </div>
            </div>
          </div>
        `;
      });
      entriesList.innerHTML = html;
    })
    .catch(err => {
      submitBtn.innerHTML = originalBtnText;
      submitBtn.disabled = false;
      alert('Error calculating eligibility. Please check connectivity.');
    });
  });
});
