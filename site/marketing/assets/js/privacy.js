/* Restores what the export moved out of privacy.html, before the page runtime starts. */
(function(d){var s=d.querySelector('script[data-dc-script]');if(s)s.textContent="\nclass Component extends DCLogic {\n  renderVals() {\n    return { accent: this.props.accent ?? '#F5822A' };\n  }\n}\n";})(document);
