/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

static int nf_isin(char c, char const *set) {
  size_t i;

  i = (size_t)-1;
  while (set[++i])
    if (c == set[i])
      return (1);
  return (0);
}

char *nf_strtrim(char const *s1, char const *set) {
  size_t left;
  size_t right;

  left = 0;
  right = nf_strlen(s1);
  while (left < right && nf_isin(s1[left], set))
    left++;
  while (right > left && nf_isin(s1[right - 1], set))
    right--;
  return (nf_substr(s1, left, right - left));
}
