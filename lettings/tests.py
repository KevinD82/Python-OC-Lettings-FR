
import pytest
from django.urls import reverse

from .models import Address, Letting


@pytest.fixture
def sample_letting(db):
    address = Address.objects.create(
        number=12,
        street='Main Street',
        city='Los Angeles',
        state='CA',
        zip_code=90001,
        country_iso_code='USA',
    )

    return Letting.objects.create(
        title='Beautiful apartment',
        address=address,
    )


def test_address_str():
    address = Address(
        number=12,
        street='Main Street',
        city='Los Angeles',
        state='CA',
        zip_code=90001,
        country_iso_code='USA',
    )

    assert str(address) == '12 Main Street'


def test_letting_str():
    letting = Letting(title='Beautiful apartment')

    assert str(letting) == 'Beautiful apartment'


@pytest.mark.django_db
def test_lettings_index(client, sample_letting):
    response = client.get(reverse('lettings:index'))

    assert response.status_code == 200
    assert 'lettings/index.html' in [t.name for t in response.templates]
    assert sample_letting in response.context['lettings_list']
    assert sample_letting.title.encode() in response.content


@pytest.mark.django_db
def test_letting_detail(client, sample_letting):
    response = client.get(
        reverse('lettings:letting', kwargs={'letting_id': sample_letting.id})
    )

    assert response.status_code == 200
    assert 'lettings/letting.html' in [t.name for t in response.templates]
    assert response.context['title'] == sample_letting.title
    assert response.context['address'] == sample_letting.address


@pytest.mark.django_db
def test_letting_not_found(client):
    response = client.get(
        reverse('lettings:letting', kwargs={'letting_id': 999999})
    )

    assert response.status_code == 404
