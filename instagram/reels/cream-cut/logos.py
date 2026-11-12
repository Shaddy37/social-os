# Brand marks for the Cream Cut kit. SVGs are read from brand/assets/logos/ in this repo (real marks only, law 11).
# Add a mark there (npm run logos -- <name>) and it works here by file name. Letter tiles for brands with no SVG: MONO.
import os
_D = os.environ.get('OS_LOGOS', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'brand', 'assets', 'logos'))
ALIAS = {'anthropic': 'claude'}
class _Logos(dict):
    def _f(self, k): return os.path.join(_D, ALIAS.get(k, k) + '.svg')
    def __getitem__(self, k): return open(self._f(k), encoding='utf-8').read()
    def __contains__(self, k): return os.path.exists(self._f(k))
LOGOS = _Logos()
MONO = {'harvard': ('CS50', '#A51C30', '#FFFFFF'), 'salesforce': ('SF', '#0176D3', '#FFFFFF'), 'helsinki': ('UH', '#0B0B0F', '#FFFFFF'), 'deeplearning': ('DL', '#0B0B0F', '#FFFFFF')}
