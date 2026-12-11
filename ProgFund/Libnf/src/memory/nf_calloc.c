/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

void *nf_calloc(size_t nmemb, size_t size) {
  void *result;

  if (size != 0 && nmemb > (size_t)-1 / size)
    return (NULL);
  result = malloc(nmemb * size);
  if (result)
    nf_bzero(result, nmemb * size);
  return (result);
}
